"""
Qt3DRender::QSceneImportFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qsceneimportfactory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QSceneImportFactory to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSceneImportFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QSceneImportFactory: a plain Python
  object standing in front of one C++ Qt3DRender::QSceneImportFactory.

  C++ hands a Qt3DRender::QSceneImportFactory around as a copy, so every C++
  Qt3DRender::QSceneImportFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QSceneImportFactory that has a ritual
  and that Python can call so far, 2 names in all: 'keys', 'create'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QSceneImportFactory::~QSceneImportFactory()': the
    destructor: Python removes its C++ Qt3DRender::QSceneImportFactory by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QSceneImportFactory is created at the first use, not
    by 'Qt3DRender::QSceneImportFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QSceneImportFactory back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QSceneImportFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def keys() -> QStringList:
    """
    Calls Qt's 'QStringList Qt3DRender::QSceneImportFactory::keys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneimportfactory.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList Qt3DRender::QSceneImportFactory::keys()
    address = Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneImportFactory4keysEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str, QStringList)
  def create(
      name: str,
      args: QStringList,
  ) -> Optional[Qt3DRender.QSceneImporter]:
    """
    Calls Qt's 'QSceneImporter *Qt3DRender::QSceneImportFactory::create(const
    QString &name, const QStringList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneimportfactory.html#create

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    args : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[Qt3DRender.QSceneImporter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSceneImporter *Qt3DRender::QSceneImportFactory::create(const QString
    #      &name, const QStringList &args)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender19QSceneImportFactory6createERK7QStringRK5QLi'
        'stIS1_E',
        name, CuteMixin._valueOf(args),
    )
    return Qt3DRender.QSceneImporter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QSceneImportFactory'

  #  Qt's '~Qt3DRender::QSceneImportFactory()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QSceneImportFactory behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender19QSceneImportFactoryD1Ev'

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

  def __copy__(self) -> QSceneImportFactory:
    """
    Gives a new Qt3DRender::QSceneImportFactory made by Qt's copy
    constructor: a C++ Qt3DRender::QSceneImportFactory of its own, which
    Python owns, holding what this one holds.
    """
    return QSceneImportFactory(self)

  def __deepcopy__(self, memo: dict) -> QSceneImportFactory:
    """As '__copy__': C++ copies a Qt3DRender::QSceneImportFactory whole."""
    return QSceneImportFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QSceneImportFactory::QSceneImportFactory()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneimportfactory.html
    """
    #  Qt3DRender::QSceneImportFactory::QSceneImportFactory()
    self._noteCreation(QSceneImportFactory, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneImportFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSceneImportFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QSceneImportFactory::QSceneImportFactory(const
    Qt3DRender::QSceneImportFactory &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneimportfactory.html

    Parameters
    ----------

    other : QSceneImportFactory
      Passed on as a value: Qt reads the C++ Qt3DRender::QSceneImportFactory,
      which stays Python's own.
    """
    #  Qt3DRender::QSceneImportFactory::QSceneImportFactory(const
    #      Qt3DRender::QSceneImportFactory &other)
    self._noteCreation(QSceneImportFactory, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneImportFactoryC1ERKS0_',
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
