"""
QtGraphicsAnchorLayout::GraphPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtGraphicsAnchorLayout::GraphPath to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class GraphPath(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtGraphicsAnchorLayout::GraphPath: a plain Python
  object standing in front of one C++ QtGraphicsAnchorLayout::GraphPath.

  C++ hands a QtGraphicsAnchorLayout::GraphPath around as a copy, so every
  C++ QtGraphicsAnchorLayout::GraphPath behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtGraphicsAnchorLayout::GraphPath yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtGraphicsAnchorLayout::GraphPath that Python can read are attributes, 2 in
  all: 'positives', 'negatives'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGraphicsAnchorLayout::GraphPath::~GraphPath()': the destructor:
    Python removes its C++ QtGraphicsAnchorLayout::GraphPath by it, and has
    no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QtGraphicsAnchorLayout::GraphPath is created at the first use,
    not by 'QtGraphicsAnchorLayout::GraphPath(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGraphicsAnchorLayout::GraphPath back gives a copy
    the ritual made for Python, in a new cute
    QtGraphicsAnchorLayout::GraphPath.
  - Each name of Qt's QtGraphicsAnchorLayout::GraphPath that has no cute
    function yet, 'constraint', 'toString', holds a function that raises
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
  __qt_class__ = 'QtGraphicsAnchorLayout::GraphPath'

  #  Qt's '~QtGraphicsAnchorLayout::GraphPath()'. Naming it makes this a
  #  value class: Python owns every C++ QtGraphicsAnchorLayout::GraphPath
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QtGraphicsAnchorLayout9GraphPathD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGraphicsAnchorLayout::GraphPath, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  positives = Field()
  negatives = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @positives.GET
  def _getPositives(self) -> QSet[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QSet<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::GraphPath::positives' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtGraphicsAnchorLayout::GraphPath. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<AnchorData *>
    #      QtGraphicsAnchorLayout::GraphPath::positives
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout9GraphPath9positives',
    )
    return QSet[QtGraphicsAnchorLayout.AnchorData]._cuteInside(address, self)

  @negatives.GET
  def _getNegatives(self) -> QSet[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QSet<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::GraphPath::negatives' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtGraphicsAnchorLayout::GraphPath. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<AnchorData *>
    #      QtGraphicsAnchorLayout::GraphPath::negatives
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout9GraphPath9negatives',
    )
    return QSet[QtGraphicsAnchorLayout.AnchorData]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @positives.SET
  def _setPositives(
      self,
      value: QSet[QtGraphicsAnchorLayout.AnchorData],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::GraphPath::positives'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QtGraphicsAnchorLayout.AnchorData](value)
    if not isinstance(value, QSet[QtGraphicsAnchorLayout.AnchorData]):
      raise TypeException(
          'positives', value, QSet[QtGraphicsAnchorLayout.AnchorData])
    #  writes the data member QSet<AnchorData *>
    #      QtGraphicsAnchorLayout::GraphPath::positives
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout9GraphPath9positives',
        self._valueOf(value),
    )

  @negatives.SET
  def _setNegatives(
      self,
      value: QSet[QtGraphicsAnchorLayout.AnchorData],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::GraphPath::negatives'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QtGraphicsAnchorLayout.AnchorData](value)
    if not isinstance(value, QSet[QtGraphicsAnchorLayout.AnchorData]):
      raise TypeException(
          'negatives', value, QSet[QtGraphicsAnchorLayout.AnchorData])
    #  writes the data member QSet<AnchorData *>
    #      QtGraphicsAnchorLayout::GraphPath::negatives
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout9GraphPath9negatives',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GraphPath:
    """
    Gives a new QtGraphicsAnchorLayout::GraphPath made by Qt's copy
    constructor: a C++ QtGraphicsAnchorLayout::GraphPath of its own, which
    Python owns, holding what this one holds.
    """
    return GraphPath(self)

  def __deepcopy__(self, memo: dict) -> GraphPath:
    """As '__copy__': C++ copies a QtGraphicsAnchorLayout::GraphPath whole."""
    return GraphPath(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::GraphPath::GraphPath()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-graphpath.html#GraphPath
    """
    #  QtGraphicsAnchorLayout::GraphPath::GraphPath()
    self._noteCreation(GraphPath, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QtGraphicsAnchorLayout9GraphPathC1Ev'))

  @overload(THIS)
  def __init__(self, other: GraphPath) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::GraphPath::GraphPath(const
    QtGraphicsAnchorLayout::GraphPath &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-graphpath.html#GraphPath

    Parameters
    ----------

    other : GraphPath
      Passed on as a value: Qt reads the C++
      QtGraphicsAnchorLayout::GraphPath, which stays Python's own.
    """
    #  QtGraphicsAnchorLayout::GraphPath::GraphPath(const
    #      QtGraphicsAnchorLayout::GraphPath &other)
    self._noteCreation(GraphPath, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QtGraphicsAnchorLayout9GraphPathC1ERKS0_',
        self._valueOf(other)))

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
  def constraint(*__, **_) -> Never:
    """
    Qt's 'QSimplexConstraint
    *QtGraphicsAnchorLayout::GraphPath::constraint(const GraphPath &path)
    const': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.GraphPath.constraint' has no cute function "
        "yet. Qt's 'QSimplexConstraint "
        "*QtGraphicsAnchorLayout::GraphPath::constraint(const GraphPath "
        "&path) const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def toString(*__, **_) -> Never:
    """
    Qt's 'QString QtGraphicsAnchorLayout::GraphPath::toString() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.GraphPath.toString' has no cute function "
        "yet. Qt's 'QString QtGraphicsAnchorLayout::GraphPath::toString() "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
