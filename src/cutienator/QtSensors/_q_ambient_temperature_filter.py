"""
QAmbientTemperatureFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qambienttemperaturesensor.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '__take_ritual__' and the class docstring, written
#  by hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, WAIT
from ..occult import Rituals
from . import QSensorFilter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAmbientTemperatureReading, QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAmbientTemperatureReading = WAIT['QAmbientTemperatureReading']
  QSensorReading = WAIT['QSensorReading']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAmbientTemperatureFilter(QSensorFilter):
  """
  The cute side of Qt's QAmbientTemperatureFilter: a plain Python object
  standing in front of one C++ QAmbientTemperatureFilter.

  It is built on the cute 'QSensorFilter', as Qt's QAmbientTemperatureFilter
  is built on Qt's QSensorFilter, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAmbientTemperatureFilter that has a ritual and that
  Python can call so far, 1 name in all: 'filter'. It can be made from
  Python; see '__init__'.

  What to expect
  --------------

  - The C++ QAmbientTemperatureFilter is created at the first use, not by
    'QAmbientTemperatureFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAmbientTemperatureFilter.
  - A class of a program built on QAmbientTemperatureFilter writes 'filter',
    worktoy's abstract method, taking a QAmbientTemperatureReading, and Qt
    calls what it wrote for each reading of a sensor the filter is added to
    with 'addFilter': it gives back whether the reading goes on to the next
    filter and to the program. It may write 'setSensor' as well, which Qt
    calls as the filter is added to a sensor and taken from it. Keep the
    object for as long as a sensor has it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAmbientTemperatureFilter'

  #  A C++ QAmbientTemperatureFilter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'. Written by hand on 2026-12-12.
  __take_ritual__ = 'ritual_take_QAmbientTemperatureFilter'

  #  The functions Qt calls itself that QAmbientTemperatureFilter is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'filter': (
          ('_ZN25QAmbientTemperatureFilter6filterEP26QAmbientTemperatureRea'
           'ding',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtSensors:QAmbientTemperatureReading'),
           )),
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAmbientTemperatureFilter::QAmbientTemperatureFilter()', which is called
    at the first use. Written by hand on 2026-12-12.

    Qt's own words: https://doc.qt.io/qt-6/qambienttemperaturefilter.html

    QAmbientTemperatureFilter has an abstract method, 'filter', so worktoy
    refuses 'QAmbientTemperatureFilter()' itself with
    'MissingImplementation': only an object of a class built on it that
    writes 'filter' is made, and the C++ object, of a Cute++ class, calls
    that 'filter'.
    """
    #  QAmbientTemperatureFilter::QAmbientTemperatureFilter()
    self._noteCreation(QAmbientTemperatureFilter, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN25QAmbientTemperatureFilterC1Ev'))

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

  @overload(QAmbientTemperatureReading)
  @overload(NoneType)
  @AbstractCute
  def filter(self, reading: Optional[QAmbientTemperatureReading]) -> bool:
    """
    Qt's 'bool QAmbientTemperatureFilter::filter(QAmbientTemperatureReading
    *reading)', an abstract method: a class built on
    QAmbientTemperatureFilter writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qambienttemperaturefilter.html#filter

    Parameters
    ----------

    reading : Optional[QAmbientTemperatureReading]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAmbientTemperatureFilter, as 'super().filter(reading)': Qt has no
      'filter' of its own to run.
    """
    #  bool QAmbientTemperatureFilter::filter(QAmbientTemperatureReading
    #      *reading)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAmbientTemperatureFilter has no 'filter' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QAmbientTemperatureFilter6filterEP26QAmbientTemperature'
        'Reading',
        self._addressOf(reading),
    )

  @overload(QSensorReading)
  def filter(self, reading: Optional[QSensorReading]) -> bool:
    """
    Calls Qt's 'bool QAmbientTemperatureFilter::filter(QSensorReading
    *reading)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qambienttemperaturefilter.html#filter

    Parameters
    ----------

    reading : Optional[QSensorReading]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAmbientTemperatureFilter::filter(QSensorReading *reading)
    return self.uglySide.call(
        'ritual_ZN25QAmbientTemperatureFilter6filterEP14QSensorReading',
        self._addressOf(reading),
    )
