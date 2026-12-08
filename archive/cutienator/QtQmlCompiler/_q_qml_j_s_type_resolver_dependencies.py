"""
QQmlJSTypeResolverDependencies binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstyperesolver_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSTypeResolverDependencies to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQmlJSTypeResolverDependencies(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSTypeResolverDependencies: a plain Python object
  standing in front of one C++ QQmlJSTypeResolverDependencies.

  C++ hands a QQmlJSTypeResolverDependencies around as a copy, so every C++
  QQmlJSTypeResolverDependencies behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlJSTypeResolverDependencies yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJSTypeResolverDependencies that Python can read are attributes, 3 in
  all: 'importer', 'mapper', 'logger'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSTypeResolverDependencies::~QQmlJSTypeResolverDependencies()':
    the destructor: Python removes its C++ QQmlJSTypeResolverDependencies by
    it, and has no other use for it.
  - Qt's 'writes the data member std::shared_ptr<QQmlJSImporter>
    QQmlJSTypeResolverDependencies::importer': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QQmlJSResourceFileMapper>
    QQmlJSTypeResolverDependencies::mapper': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QQmlJSLogger>
    QQmlJSTypeResolverDependencies::logger': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlJSTypeResolverDependencies is created at the first use, not
    by 'QQmlJSTypeResolverDependencies(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSTypeResolverDependencies back gives a copy the
    ritual made for Python, in a new cute QQmlJSTypeResolverDependencies.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSTypeResolverDependencies'

  #  Qt's '~QQmlJSTypeResolverDependencies()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlJSTypeResolverDependencies behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQmlJSTypeResolverDependenciesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSTypeResolverDependencies, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  importer = Field()
  mapper = Field()
  logger = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importer.GET
  def _getImporter(self) -> Optional[QQmlJSImporter]:
    """
    Reads Qt's data member 'std::shared_ptr<QQmlJSImporter>
    QQmlJSTypeResolverDependencies::importer'.
    """
    #  reads the data member std::shared_ptr<QQmlJSImporter>
    #      QQmlJSTypeResolverDependencies::importer
    address = self.uglySide.call(
        'ritual_get_30QQmlJSTypeResolverDependencies8importer',
    )
    from . import QQmlJSImporter
    return QQmlJSImporter._cuteShared(
        address,
        'QtQmlCompiler',
        'QQmlJSTypeResolverDependencies__ssp_QQmlJSImporter')

  @mapper.GET
  def _getMapper(self) -> Optional[QQmlJSResourceFileMapper]:
    """
    Reads Qt's data member 'std::shared_ptr<QQmlJSResourceFileMapper>
    QQmlJSTypeResolverDependencies::mapper'.
    """
    #  reads the data member std::shared_ptr<QQmlJSResourceFileMapper>
    #      QQmlJSTypeResolverDependencies::mapper
    address = self.uglySide.call(
        'ritual_get_30QQmlJSTypeResolverDependencies6mapper',
    )
    from . import QQmlJSResourceFileMapper
    return QQmlJSResourceFileMapper._cuteShared(
        address,
        'QtQmlCompiler',
        'QQmlJSTypeResolverDependencies__ssp_QQmlJSResourceFileMapper')

  @logger.GET
  def _getLogger(self) -> Optional[QQmlJSLogger]:
    """
    Reads Qt's data member 'std::shared_ptr<QQmlJSLogger>
    QQmlJSTypeResolverDependencies::logger'.
    """
    #  reads the data member std::shared_ptr<QQmlJSLogger>
    #      QQmlJSTypeResolverDependencies::logger
    address = self.uglySide.call(
        'ritual_get_30QQmlJSTypeResolverDependencies6logger',
    )
    from . import QQmlJSLogger
    return QQmlJSLogger._cuteShared(
        address,
        'QtQmlCompiler',
        'QQmlJSTypeResolverDependencies__ssp_QQmlJSLogger')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSTypeResolverDependencies:
    """
    Gives a new QQmlJSTypeResolverDependencies made by Qt's copy constructor:
    a C++ QQmlJSTypeResolverDependencies of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlJSTypeResolverDependencies(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSTypeResolverDependencies:
    """As '__copy__': C++ copies a QQmlJSTypeResolverDependencies whole."""
    return QQmlJSTypeResolverDependencies(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstyperesolverdependencies.html
    """
    #  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies()
    self._noteCreation(
        QQmlJSTypeResolverDependencies, lambda: Rituals.callFrom(
            'QtQmlCompiler', 'ritual_ZN30QQmlJSTypeResolverDependenciesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlJSTypeResolverDependencies) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies(const
    QQmlJSTypeResolverDependencies &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstyperesolverdependencies.html

    Parameters
    ----------

    other : QQmlJSTypeResolverDependencies
      Passed on as a value: Qt reads the C++ QQmlJSTypeResolverDependencies,
      which stays Python's own.
    """
    #  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies(const
    #      QQmlJSTypeResolverDependencies &other)
    self._noteCreation(
        QQmlJSTypeResolverDependencies, lambda: Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZN30QQmlJSTypeResolverDependenciesC1ERKS_',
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
