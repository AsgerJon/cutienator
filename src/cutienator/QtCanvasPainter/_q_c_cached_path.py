"""
QCCachedPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCCachedPath to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash


class QCCachedPath(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCCachedPath: a plain Python object standing in front
  of one C++ QCCachedPath.

  C++ hands a QCCachedPath around as a copy, so every C++ QCCachedPath behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCCachedPath yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCCachedPath that Python can
  read are attributes, 3 in all: 'pathGroup', 'pathIterations',
  'commandsCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCCachedPath::~QCCachedPath()': the destructor: Python removes its
    C++ QCCachedPath by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCCachedPath is created at the first use, not by
    'QCCachedPath(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCCachedPath back gives a copy the ritual made for
    Python, in a new cute QCCachedPath.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCCachedPath'

  #  Qt's '~QCCachedPath()'. Naming it makes this a value class: Python owns
  #  every C++ QCCachedPath behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QCCachedPathD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCCachedPath, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  pathGroup = Field()
  pathIterations = Field()
  commandsCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathGroup.GET
  def _getPathGroup(self) -> int:
    """
    Reads Qt's data member 'int QCCachedPath::pathGroup'.
    """
    #  reads the data member int QCCachedPath::pathGroup
    return self.uglySide.call('ritual_get_12QCCachedPath9pathGroup')

  @pathIterations.GET
  def _getPathIterations(self) -> int:
    """
    Reads Qt's data member 'int QCCachedPath::pathIterations'.
    """
    #  reads the data member int QCCachedPath::pathIterations
    return self.uglySide.call('ritual_get_12QCCachedPath14pathIterations')

  @commandsCount.GET
  def _getCommandsCount(self) -> int:
    """
    Reads Qt's data member 'int QCCachedPath::commandsCount'.
    """
    #  reads the data member int QCCachedPath::commandsCount
    return self.uglySide.call('ritual_get_12QCCachedPath13commandsCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathGroup.SET
  def _setPathGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCCachedPath::pathGroup'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathGroup', value, int)
    #  writes the data member int QCCachedPath::pathGroup
    self.uglySide.call('ritual_set_12QCCachedPath9pathGroup', value)

  @pathIterations.SET
  def _setPathIterations(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCCachedPath::pathIterations'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathIterations', value, int)
    #  writes the data member int QCCachedPath::pathIterations
    self.uglySide.call('ritual_set_12QCCachedPath14pathIterations', value)

  @commandsCount.SET
  def _setCommandsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCCachedPath::commandsCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('commandsCount', value, int)
    #  writes the data member int QCCachedPath::commandsCount
    self.uglySide.call('ritual_set_12QCCachedPath13commandsCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCCachedPath:
    """
    Gives a new QCCachedPath made by Qt's copy constructor: a C++
    QCCachedPath of its own, which Python owns, holding what this one holds.
    """
    return QCCachedPath(self)

  def __deepcopy__(self, memo: dict) -> QCCachedPath:
    """As '__copy__': C++ copies a QCCachedPath whole."""
    return QCCachedPath(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCCachedPath::QCCachedPath()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccachedpath.html#QCCachedPath
    """
    #  QCCachedPath::QCCachedPath()
    self._noteCreation(QCCachedPath, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN12QCCachedPathC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCCachedPath) -> None:
    """
    Notes what was given, for Qt's 'QCCachedPath::QCCachedPath(const
    QCCachedPath &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccachedpath.html#QCCachedPath

    Parameters
    ----------

    other : QCCachedPath
      Passed on as a value: Qt reads the C++ QCCachedPath, which stays
      Python's own.
    """
    #  QCCachedPath::QCCachedPath(const QCCachedPath &other)
    self._noteCreation(QCCachedPath, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN12QCCachedPathC1ERKS_',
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


#  Qt's 'QHash<uint, QCCachedPath>', which 'QHash['quint32', QCCachedPath]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    'quint32', QCCachedPath, 'value',
    make='ritual_map_make_QHash_quint32_QCCachedPath',
    put='ritual_map_put_QHash_quint32_QCCachedPath',
    size='ritual_map_size_QHash_quint32_QCCachedPath',
    key='ritual_map_key_QHash_quint32_QCCachedPath',
    value='ritual_map_value_QHash_quint32_QCCachedPath',
    has='ritual_map_has_QHash_quint32_QCCachedPath',
    get='ritual_map_get_QHash_quint32_QCCachedPath',
    drop='ritual_map_drop_QHash_quint32_QCCachedPath',
)
