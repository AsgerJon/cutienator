"""
QQuick3DProfilerSceneGraphData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DProfilerSceneGraphData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QQuick3DProfilerSceneGraphData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DProfilerSceneGraphData: a plain Python object
  standing in front of one C++ QQuick3DProfilerSceneGraphData.

  C++ hands a QQuick3DProfilerSceneGraphData around as a copy, so every C++
  QQuick3DProfilerSceneGraphData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuick3DProfilerSceneGraphData yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DProfilerSceneGraphData::~QQuick3DProfilerSceneGraphData()':
    the destructor: Python removes its C++ QQuick3DProfilerSceneGraphData by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQuick3DProfilerSceneGraphData is created at the first use, not
    by 'QQuick3DProfilerSceneGraphData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DProfilerSceneGraphData back gives a copy the
    ritual made for Python, in a new cute QQuick3DProfilerSceneGraphData.
  - Each name of Qt's QQuick3DProfilerSceneGraphData that has no cute
    function yet, 'timings', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQuick3DProfilerSceneGraphData, each a
  #  class in here as in C++.

  class TimingData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DProfilerSceneGraphData::TimingData: a plain
    Python object standing in front of one C++
    QQuick3DProfilerSceneGraphData::TimingData.

    C++ hands a QQuick3DProfilerSceneGraphData::TimingData around as a copy,
    so every C++ QQuick3DProfilerSceneGraphData::TimingData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DProfilerSceneGraphData::TimingData yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DProfilerSceneGraphData::TimingData::~TimingData()': the
      destructor: Python removes its C++
      QQuick3DProfilerSceneGraphData::TimingData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuick3DProfilerSceneGraphData::TimingData is created at the
      first use, not by 'QQuick3DProfilerSceneGraphData::TimingData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DProfilerSceneGraphData::TimingData back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DProfilerSceneGraphData::TimingData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DProfilerSceneGraphData::TimingData'

    #  Qt's '~QQuick3DProfilerSceneGraphData::TimingData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuick3DProfilerSceneGraphData::TimingData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuick3DProfilerSceneGraphData10TimingDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TimingData:
      """
      Gives a new QQuick3DProfilerSceneGraphData::TimingData made by Qt's
      copy constructor: a C++ QQuick3DProfilerSceneGraphData::TimingData of
      its own, which Python owns, holding what this one holds.
      """
      return QQuick3DProfilerSceneGraphData.TimingData(self)

    def __deepcopy__(self, memo: dict) -> TimingData:
      """As '__copy__': C++ copies a QQuick3DProfilerSceneGraphData::TimingData whole."""
      return QQuick3DProfilerSceneGraphData.TimingData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DProfilerSceneGraphData::TimingData::TimingData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata-timingdata.html
      """
      #  QQuick3DProfilerSceneGraphData::TimingData::TimingData()
      self._noteCreation(
          QQuick3DProfilerSceneGraphData.TimingData,
          lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN30QQuick3DProfilerSceneGraphData10TimingDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DProfilerSceneGraphData.TimingData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DProfilerSceneGraphData::TimingData::TimingData(const
      QQuick3DProfilerSceneGraphData::TimingData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata-timingdata.html

      Parameters
      ----------

      other : QQuick3DProfilerSceneGraphData.TimingData
        Passed on as a value: Qt reads the C++
        QQuick3DProfilerSceneGraphData::TimingData, which stays Python's own.
      """
      #  QQuick3DProfilerSceneGraphData::TimingData::TimingData(const
      #      QQuick3DProfilerSceneGraphData::TimingData &other)
      self._noteCreation(
          QQuick3DProfilerSceneGraphData.TimingData,
          lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN30QQuick3DProfilerSceneGraphData10TimingDataC1ERKS0'
              '_',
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

  class Timings(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DProfilerSceneGraphData::Timings: a plain
    Python object standing in front of one C++
    QQuick3DProfilerSceneGraphData::Timings.

    C++ hands a QQuick3DProfilerSceneGraphData::Timings around as a copy, so
    every C++ QQuick3DProfilerSceneGraphData::Timings behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DProfilerSceneGraphData::Timings yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DProfilerSceneGraphData::Timings that Python can read are
    attributes, 1 in all: 'nesting'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DProfilerSceneGraphData::Timings::~Timings()': the
      destructor: Python removes its C++
      QQuick3DProfilerSceneGraphData::Timings by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DProfilerSceneGraphData::Timings is created at the first
      use, not by 'QQuick3DProfilerSceneGraphData::Timings(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DProfilerSceneGraphData::Timings back gives
      a copy the ritual made for Python, in a new cute
      QQuick3DProfilerSceneGraphData::Timings.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DProfilerSceneGraphData::Timings'

    #  Qt's '~QQuick3DProfilerSceneGraphData::Timings()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuick3DProfilerSceneGraphData::Timings behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuick3DProfilerSceneGraphData7TimingsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DProfilerSceneGraphData::Timings, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    nesting = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nesting.GET
    def _getNesting(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuick3DProfilerSceneGraphData::Timings::nesting'.
      """
      #  reads the data member uint
      #      QQuick3DProfilerSceneGraphData::Timings::nesting
      return self.uglySide.call(
          'ritual_get_30QQuick3DProfilerSceneGraphData7Timings7nesting',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nesting.SET
    def _setNesting(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuick3DProfilerSceneGraphData::Timings::nesting'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nesting', value, int)
      #  writes the data member uint
      #      QQuick3DProfilerSceneGraphData::Timings::nesting
      self.uglySide.call(
          'ritual_set_30QQuick3DProfilerSceneGraphData7Timings7nesting',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Timings:
      """
      Gives a new QQuick3DProfilerSceneGraphData::Timings made by Qt's copy
      constructor: a C++ QQuick3DProfilerSceneGraphData::Timings of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DProfilerSceneGraphData.Timings(self)

    def __deepcopy__(self, memo: dict) -> Timings:
      """As '__copy__': C++ copies a QQuick3DProfilerSceneGraphData::Timings whole."""
      return QQuick3DProfilerSceneGraphData.Timings(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DProfilerSceneGraphData::Timings::Timings()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata-timings.html
      """
      #  QQuick3DProfilerSceneGraphData::Timings::Timings()
      self._noteCreation(
          QQuick3DProfilerSceneGraphData.Timings, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN30QQuick3DProfilerSceneGraphData7TimingsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DProfilerSceneGraphData.Timings,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DProfilerSceneGraphData::Timings::Timings(const
      QQuick3DProfilerSceneGraphData::Timings &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata-timings.html

      Parameters
      ----------

      other : QQuick3DProfilerSceneGraphData.Timings
        Passed on as a value: Qt reads the C++
        QQuick3DProfilerSceneGraphData::Timings, which stays Python's own.
      """
      #  QQuick3DProfilerSceneGraphData::Timings::Timings(const
      #      QQuick3DProfilerSceneGraphData::Timings &other)
      self._noteCreation(
          QQuick3DProfilerSceneGraphData.Timings, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN30QQuick3DProfilerSceneGraphData7TimingsC1ERKS0_',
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
  __qt_class__ = 'QQuick3DProfilerSceneGraphData'

  #  Qt's '~QQuick3DProfilerSceneGraphData()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DProfilerSceneGraphData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQuick3DProfilerSceneGraphDataD1Ev'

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

  def __copy__(self) -> QQuick3DProfilerSceneGraphData:
    """
    Gives a new QQuick3DProfilerSceneGraphData made by Qt's copy constructor:
    a C++ QQuick3DProfilerSceneGraphData of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DProfilerSceneGraphData(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DProfilerSceneGraphData:
    """As '__copy__': C++ copies a QQuick3DProfilerSceneGraphData whole."""
    return QQuick3DProfilerSceneGraphData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata.html
    """
    #  QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData()
    self._noteCreation(
        QQuick3DProfilerSceneGraphData, lambda: Rituals.callFrom(
            'QtQuick3DUtils',
            'ritual_ZN30QQuick3DProfilerSceneGraphDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DProfilerSceneGraphData) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData(const
    QQuick3DProfilerSceneGraphData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerscenegraphdata.html

    Parameters
    ----------

    other : QQuick3DProfilerSceneGraphData
      Passed on as a value: Qt reads the C++ QQuick3DProfilerSceneGraphData,
      which stays Python's own.
    """
    #  QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData(const
    #      QQuick3DProfilerSceneGraphData &other)
    self._noteCreation(
        QQuick3DProfilerSceneGraphData, lambda: Rituals.callFrom(
            'QtQuick3DUtils',
            'ritual_ZN30QQuick3DProfilerSceneGraphDataC1ERKS_',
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
  def timings(*__, **_) -> Never:
    """
    Qt's 'QQuick3DProfilerSceneGraphData::timings': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QQuick3DProfilerSceneGraphData.timings' has no cute function yet. "
        "Qt's 'QQuick3DProfilerSceneGraphData::timings': a template: a "
        "pattern and no single function.")
