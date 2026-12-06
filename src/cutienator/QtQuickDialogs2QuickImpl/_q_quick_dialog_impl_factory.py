"""
QQuickDialogImplFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickdialogimplfactory_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickDialogImplFactory to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuickDialogs2Utils import QQuickDialogType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtGui import QPlatformDialogHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDialogImplFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickDialogImplFactory: a plain Python object
  standing in front of one C++ QQuickDialogImplFactory.

  C++ hands a QQuickDialogImplFactory around as a copy, so every C++
  QQuickDialogImplFactory behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickDialogImplFactory that has a ritual and that
  Python can call so far, 1 name in all: 'createPlatformDialogHelper'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickDialogImplFactory::~QQuickDialogImplFactory()': the
    destructor: Python removes its C++ QQuickDialogImplFactory by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQuickDialogImplFactory is created at the first use, not by
    'QQuickDialogImplFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickDialogImplFactory back gives a copy the ritual
    made for Python, in a new cute QQuickDialogImplFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickDialogType, QObject)
  @overload(QQuickDialogType, NoneType)
  def createPlatformDialogHelper(
      type: QQuickDialogType,
      parent: Optional[QObject],
  ) -> Optional[QPlatformDialogHelper]:
    """
    Calls Qt's 'std::unique_ptr<QPlatformDialogHelper>
    QQuickDialogImplFactory::createPlatformDialogHelper(QQuickDialogType
    type, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdialogimplfactory.html

    Parameters
    ----------

    type : QQuickDialogType
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformDialogHelper]
      The object Qt gave out of its std::unique_ptr<QPlatformDialogHelper>,
      which Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QPlatformDialogHelper>
    #      QQuickDialogImplFactory::createPlatformDialogHelper(
    #      QQuickDialogType type, QObject *parent)
    address = Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN23QQuickDialogImplFactory26createPlatformDialogHelperE16Q'
        'QuickDialogTypeP7QObject',
        type.value, CuteMixin._addressOf(parent, 'QObject'),
    )
    from ..QtGui import QPlatformDialogHelper
    return QPlatformDialogHelper._cuteTaken(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDialogImplFactory'

  #  Qt's '~QQuickDialogImplFactory()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickDialogImplFactory behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQuickDialogImplFactoryD1Ev'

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

  def __copy__(self) -> QQuickDialogImplFactory:
    """
    Gives a new QQuickDialogImplFactory made by Qt's copy constructor: a C++
    QQuickDialogImplFactory of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickDialogImplFactory(self)

  def __deepcopy__(self, memo: dict) -> QQuickDialogImplFactory:
    """As '__copy__': C++ copies a QQuickDialogImplFactory whole."""
    return QQuickDialogImplFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDialogImplFactory::QQuickDialogImplFactory()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdialogimplfactory.html
    """
    #  QQuickDialogImplFactory::QQuickDialogImplFactory()
    self._noteCreation(QQuickDialogImplFactory, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl', 'ritual_ZN23QQuickDialogImplFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickDialogImplFactory) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDialogImplFactory::QQuickDialogImplFactory(const
    QQuickDialogImplFactory &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdialogimplfactory.html

    Parameters
    ----------

    other : QQuickDialogImplFactory
      Passed on as a value: Qt reads the C++ QQuickDialogImplFactory, which
      stays Python's own.
    """
    #  QQuickDialogImplFactory::QQuickDialogImplFactory(const
    #      QQuickDialogImplFactory &other)
    self._noteCreation(QQuickDialogImplFactory, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN23QQuickDialogImplFactoryC1ERKS_',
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
