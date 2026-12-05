"""
Qt3DRender::QSceneExportFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qsceneexportfactory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QSceneExportFactory to be private: it declares the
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


class QSceneExportFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QSceneExportFactory: a plain Python
  object standing in front of one C++ Qt3DRender::QSceneExportFactory.

  C++ hands a Qt3DRender::QSceneExportFactory around as a copy, so every C++
  Qt3DRender::QSceneExportFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QSceneExportFactory that has a ritual
  and that Python can call so far, 2 names in all: 'keys', 'create'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QSceneExportFactory::~QSceneExportFactory()': the
    destructor: Python removes its C++ Qt3DRender::QSceneExportFactory by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QSceneExportFactory is created at the first use, not
    by 'Qt3DRender::QSceneExportFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QSceneExportFactory back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QSceneExportFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def keys() -> QStringList:
    """
    Calls Qt's 'QStringList Qt3DRender::QSceneExportFactory::keys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneexportfactory.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList Qt3DRender::QSceneExportFactory::keys()
    address = Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneExportFactory4keysEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str, QStringList)
  def create(
      name: str,
      args: QStringList,
  ) -> Optional[Qt3DRender.QSceneExporter]:
    """
    Calls Qt's 'QSceneExporter *Qt3DRender::QSceneExportFactory::create(const
    QString &name, const QStringList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneexportfactory.html#create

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

    Optional[Qt3DRender.QSceneExporter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSceneExporter *Qt3DRender::QSceneExportFactory::create(const QString
    #      &name, const QStringList &args)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender19QSceneExportFactory6createERK7QStringRK5QLi'
        'stIS1_E',
        name, CuteMixin._valueOf(args),
    )
    return Qt3DRender.QSceneExporter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QSceneExportFactory'

  #  Qt's '~Qt3DRender::QSceneExportFactory()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QSceneExportFactory behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender19QSceneExportFactoryD1Ev'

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

  def __copy__(self) -> QSceneExportFactory:
    """
    Gives a new Qt3DRender::QSceneExportFactory made by Qt's copy
    constructor: a C++ Qt3DRender::QSceneExportFactory of its own, which
    Python owns, holding what this one holds.
    """
    return QSceneExportFactory(self)

  def __deepcopy__(self, memo: dict) -> QSceneExportFactory:
    """As '__copy__': C++ copies a Qt3DRender::QSceneExportFactory whole."""
    return QSceneExportFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QSceneExportFactory::QSceneExportFactory()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneexportfactory.html
    """
    #  Qt3DRender::QSceneExportFactory::QSceneExportFactory()
    self._noteCreation(QSceneExportFactory, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneExportFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSceneExportFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QSceneExportFactory::QSceneExportFactory(const
    Qt3DRender::QSceneExportFactory &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsceneexportfactory.html

    Parameters
    ----------

    other : QSceneExportFactory
      Passed on as a value: Qt reads the C++ Qt3DRender::QSceneExportFactory,
      which stays Python's own.
    """
    #  Qt3DRender::QSceneExportFactory::QSceneExportFactory(const
    #      Qt3DRender::QSceneExportFactory &other)
    self._noteCreation(QSceneExportFactory, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QSceneExportFactoryC1ERKS0_',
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
