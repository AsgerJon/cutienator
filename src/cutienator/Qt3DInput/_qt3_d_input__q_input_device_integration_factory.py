"""
Qt3DInput::QInputDeviceIntegrationFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputdeviceintegrationfactory_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QInputDeviceIntegrationFactory to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QInputDeviceIntegrationFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QInputDeviceIntegrationFactory: a plain
  Python object standing in front of one C++
  Qt3DInput::QInputDeviceIntegrationFactory.

  C++ hands a Qt3DInput::QInputDeviceIntegrationFactory around as a copy, so
  every C++ Qt3DInput::QInputDeviceIntegrationFactory behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QInputDeviceIntegrationFactory yet. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QInputDeviceIntegrationFactory::
    ~QInputDeviceIntegrationFactory()': the destructor: Python removes its
    C++ Qt3DInput::QInputDeviceIntegrationFactory by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputDeviceIntegrationFactory is created at the first
    use, not by 'Qt3DInput::QInputDeviceIntegrationFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QInputDeviceIntegrationFactory back gives
    a copy the ritual made for Python, in a new cute
    Qt3DInput::QInputDeviceIntegrationFactory.
  - Each name of Qt's Qt3DInput::QInputDeviceIntegrationFactory that has no
    cute function yet, 'create', 'keys', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputDeviceIntegrationFactory'

  #  Qt's '~Qt3DInput::QInputDeviceIntegrationFactory()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DInput::QInputDeviceIntegrationFactory behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN9Qt3DInput30QInputDeviceIntegrationFactoryD1Ev')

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

  def __copy__(self) -> QInputDeviceIntegrationFactory:
    """
    Gives a new Qt3DInput::QInputDeviceIntegrationFactory made by Qt's copy
    constructor: a C++ Qt3DInput::QInputDeviceIntegrationFactory of its own,
    which Python owns, holding what this one holds.
    """
    return QInputDeviceIntegrationFactory(self)

  def __deepcopy__(self, memo: dict) -> QInputDeviceIntegrationFactory:
    """As '__copy__': C++ copies a Qt3DInput::QInputDeviceIntegrationFactory whole."""
    return QInputDeviceIntegrationFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputDeviceIntegrationFactory::
    QInputDeviceIntegrationFactory()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputdeviceintegrationfactory.html
    """
    #  Qt3DInput::QInputDeviceIntegrationFactory::
    #      QInputDeviceIntegrationFactory()
    self._noteCreation(
        QInputDeviceIntegrationFactory, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput30QInputDeviceIntegrationFactoryC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QInputDeviceIntegrationFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputDeviceIntegrationFactory::
    QInputDeviceIntegrationFactory(const
    Qt3DInput::QInputDeviceIntegrationFactory &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputdeviceintegrationfactory.html

    Parameters
    ----------

    other : QInputDeviceIntegrationFactory
      Passed on as a value: Qt reads the C++
      Qt3DInput::QInputDeviceIntegrationFactory, which stays Python's own.
    """
    #  Qt3DInput::QInputDeviceIntegrationFactory::
    #      QInputDeviceIntegrationFactory(const
    #      Qt3DInput::QInputDeviceIntegrationFactory &other)
    self._noteCreation(
        QInputDeviceIntegrationFactory, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput30QInputDeviceIntegrationFactoryC1ERKS0_',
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
  def create(*__, **_) -> Never:
    """
    Qt's 'QInputDeviceIntegration
    *Qt3DInput::QInputDeviceIntegrationFactory::create(const QString &name,
    const QStringList &args)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'loader'.
    """
    raise NotImplementedError(
        "'Qt3DInput.QInputDeviceIntegrationFactory.create' has no cute "
        "function yet. Qt's 'QInputDeviceIntegration "
        "*Qt3DInput::QInputDeviceIntegrationFactory::create(const QString "
        "&name, const QStringList &args)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'loader'.")

  @staticmethod
  def keys(*__, **_) -> Never:
    """
    Qt's 'QStringList Qt3DInput::QInputDeviceIntegrationFactory::keys()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'loader'.
    """
    raise NotImplementedError(
        "'Qt3DInput.QInputDeviceIntegrationFactory.keys' has no cute "
        "function yet. Qt's 'QStringList "
        "Qt3DInput::QInputDeviceIntegrationFactory::keys()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'loader'.")
