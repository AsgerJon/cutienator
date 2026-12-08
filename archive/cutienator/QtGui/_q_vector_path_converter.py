"""
QVectorPathConverter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainterpath_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVectorPathConverter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QPainterPath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QVectorPath


class QVectorPathConverter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVectorPathConverter: a plain Python object standing
  in front of one C++ QVectorPathConverter.

  What exists
  -----------

  Every function of Qt's QVectorPathConverter that has a ritual and that
  Python can call so far, 1 name in all: 'vectorPath'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QVectorPathConverter that Python can read are attributes, 1 in all:
  'pathData'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QVectorPathConverter is created at the first use, not by
    'QVectorPathConverter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVectorPathConverter.
  """

  #  The classes Qt writes inside QVectorPathConverter, each a class in here
  #  as in C++.

  class QVectorPathData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVectorPathConverter::QVectorPathData: a plain
    Python object standing in front of one C++
    QVectorPathConverter::QVectorPathData.

    C++ hands a QVectorPathConverter::QVectorPathData around as a copy, so
    every C++ QVectorPathConverter::QVectorPathData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QVectorPathConverter::QVectorPathData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QVectorPathConverter::QVectorPathData that Python can read are
    attributes, 1 in all: 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVectorPathConverter::QVectorPathData::~QVectorPathData()': the
      destructor: Python removes its C++
      QVectorPathConverter::QVectorPathData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QVectorPathConverter::QVectorPathData is created at the first
      use, not by 'QVectorPathConverter::QVectorPathData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVectorPathConverter::QVectorPathData back gives a
      copy the ritual made for Python, in a new cute
      QVectorPathConverter::QVectorPathData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVectorPathConverter::QVectorPathData'

    #  Qt's '~QVectorPathConverter::QVectorPathData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QVectorPathConverter::QVectorPathData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QVectorPathConverter15QVectorPathDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVectorPathConverter::QVectorPathData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QVectorPathConverter::QVectorPathData::flags'.
      """
      #  reads the data member uint
      #      QVectorPathConverter::QVectorPathData::flags
      return self.uglySide.call(
          'ritual_get_20QVectorPathConverter15QVectorPathData5flags',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QVectorPathConverter::QVectorPathData::flags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member uint
      #      QVectorPathConverter::QVectorPathData::flags
      self.uglySide.call(
          'ritual_set_20QVectorPathConverter15QVectorPathData5flags', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QVectorPathData:
      """
      Gives a new QVectorPathConverter::QVectorPathData made by Qt's copy
      constructor: a C++ QVectorPathConverter::QVectorPathData of its own,
      which Python owns, holding what this one holds.
      """
      return QVectorPathConverter.QVectorPathData(self)

    def __deepcopy__(self, memo: dict) -> QVectorPathData:
      """As '__copy__': C++ copies a QVectorPathConverter::QVectorPathData whole."""
      return QVectorPathConverter.QVectorPathData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QList[QPainterPath.Element], bool, bool)
    def __init__(
        self,
        path: QList[QPainterPath.Element],
        hasWindingFill: bool,
        convex: bool,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVectorPathConverter::QVectorPathData::QVectorPathData(const
      QList<QPainterPath::Element> &path, bool hasWindingFill, bool convex)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvectorpathconverter-qvectorpathdata.html

      Parameters
      ----------

      path : QList[QPainterPath.Element]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      hasWindingFill : bool
        Passed on as it is.

      convex : bool
        Passed on as it is.
      """
      #  QVectorPathConverter::QVectorPathData::QVectorPathData(const
      #      QList<QPainterPath::Element> &path, bool hasWindingFill, bool
      #      convex)
      self._noteCreation(
          QVectorPathConverter.QVectorPathData, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QVectorPathConverter15QVectorPathDataC1ERK5QListI'
              'N12QPainterPath7ElementEEbb',
              self._valueOf(path), hasWindingFill, convex,
          ))

    @overload(THIS)
    def __init__(self, other: QVectorPathConverter.QVectorPathData) -> None:
      """
      Notes what was given, for Qt's
      'QVectorPathConverter::QVectorPathData::QVectorPathData(const
      QVectorPathConverter::QVectorPathData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvectorpathconverter-qvectorpathdata.html

      Parameters
      ----------

      other : QVectorPathConverter.QVectorPathData
        Passed on as a value: Qt reads the C++
        QVectorPathConverter::QVectorPathData, which stays Python's own.
      """
      #  QVectorPathConverter::QVectorPathData::QVectorPathData(const
      #      QVectorPathConverter::QVectorPathData &other)
      self._noteCreation(
          QVectorPathConverter.QVectorPathData, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QVectorPathConverter15QVectorPathDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVectorPathConverter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVectorPathConverter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pathData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathData.GET
  def _getPathData(self) -> QVectorPathData:
    """
    Reads Qt's data member 'QVectorPathConverter::QVectorPathData
    QVectorPathConverter::pathData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QVectorPathConverter. It keeps this object alive while it is held.
    """
    #  reads the data member QVectorPathData QVectorPathConverter::pathData
    address = self.uglySide.call(
        'ritual_get_20QVectorPathConverter8pathData',
    )
    return QVectorPathConverter.QVectorPathData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathData.SET
  def _setPathData(self, value: QVectorPathData) -> None:
    """
    Writes Qt's data member 'QVectorPathConverter::QVectorPathData
    QVectorPathConverter::pathData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVectorPathConverter.QVectorPathData):
      raise TypeException(
          'pathData', value, QVectorPathConverter.QVectorPathData)
    #  writes the data member QVectorPathData QVectorPathConverter::pathData
    self.uglySide.call(
        'ritual_set_20QVectorPathConverter8pathData', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QPainterPath.Element], bool, bool)
  def __init__(
      self,
      path: QList[QPainterPath.Element],
      hasWindingFill: bool,
      convex: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QVectorPathConverter::QVectorPathConverter(const
    QList<QPainterPath::Element> &path, bool hasWindingFill, bool convex)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvectorpathconverter.html#QVectorPathConverter

    Parameters
    ----------

    path : QList[QPainterPath.Element]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hasWindingFill : bool
      Passed on as it is.

    convex : bool
      Passed on as it is.
    """
    #  QVectorPathConverter::QVectorPathConverter(const
    #      QList<QPainterPath::Element> &path, bool hasWindingFill, bool
    #      convex)
    self._noteCreation(QVectorPathConverter, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QVectorPathConverterC1ERK5QListIN12QPainterPath7Element'
        'EEbb',
        self._valueOf(path), hasWindingFill, convex,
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

  def vectorPath(self) -> Optional[QVectorPath]:
    """
    Calls Qt's 'const QVectorPath &QVectorPathConverter::vectorPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvectorpathconverter.html#vectorPath

    Returns
    -------

    Optional[QVectorPath]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QVectorPath &QVectorPathConverter::vectorPath()
    address = self.uglySide.call(
        'ritual_ZN20QVectorPathConverter10vectorPathEv',
    )
    from . import QVectorPath
    return QVectorPath._cuteAt(address)
