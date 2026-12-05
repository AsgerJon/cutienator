"""
QNmeaReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeapositioninfosource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QNmeaReader to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNmeaPositionInfoSourcePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNmeaPositionInfoSourcePrivate = WAIT['QNmeaPositionInfoSourcePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNmeaReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNmeaReader: a plain Python object standing in front
  of one C++ QNmeaReader.

  What exists
  -----------

  Every function of Qt's QNmeaReader that has a ritual and that Python can
  call so far, 1 name in all: 'readAvailableData'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QNmeaReader that
  Python can read are attributes, 1 in all: 'm_proxy'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNmeaReader::~QNmeaReader()': the destructor: Python never removes
    a C++ QNmeaReader.

  What to expect
  --------------

  - The C++ QNmeaReader is created at the first use, not by
    'QNmeaReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNmeaReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaReader'

  #  A C++ QNmeaReader Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNmeaReader'

  #  The functions Qt calls itself that QNmeaReader is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'readAvailableData': (
          ('_ZN11QNmeaReader17readAvailableDataEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaReader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_proxy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.GET
  def _getM_proxy(self) -> Optional[QNmeaPositionInfoSourcePrivate]:
    """
    Reads Qt's data member 'QNmeaPositionInfoSourcePrivate *
    QNmeaReader::m_proxy'.
    """
    #  reads the data member QNmeaPositionInfoSourcePrivate *
    #      QNmeaReader::m_proxy
    address = self._callAs('QNmeaReader', 'ritual_get_11QNmeaReader7m_proxy')
    from . import QNmeaPositionInfoSourcePrivate
    return QNmeaPositionInfoSourcePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.SET
  def _setM_proxy(self, value: QNmeaPositionInfoSourcePrivate) -> None:
    """
    Writes Qt's data member 'QNmeaPositionInfoSourcePrivate *
    QNmeaReader::m_proxy'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from . import QNmeaPositionInfoSourcePrivate
    if not isinstance(value, (QNmeaPositionInfoSourcePrivate, NoneType)):
      raise TypeException(
          'm_proxy', value, QNmeaPositionInfoSourcePrivate, NoneType)
    #  writes the data member QNmeaPositionInfoSourcePrivate *
    #      QNmeaReader::m_proxy
    self._callAs(
        'QNmeaReader', 'ritual_set_11QNmeaReader7m_proxy',
        self._addressOf(value),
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

  @overload(QNmeaPositionInfoSourcePrivate)
  @overload(NoneType)
  def __init__(
      self,
      sourcePrivate: Optional[QNmeaPositionInfoSourcePrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaReader::QNmeaReader(QNmeaPositionInfoSourcePrivate
    *sourcePrivate)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnmeareader.html#QNmeaReader

    Parameters
    ----------

    sourcePrivate : Optional[QNmeaPositionInfoSourcePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QNmeaReader::QNmeaReader(QNmeaPositionInfoSourcePrivate
    #      *sourcePrivate)
    self._noteCreation(QNmeaReader, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN11QNmeaReaderC1EP30QNmeaPositionInfoSourcePrivate',
        self._addressOf(sourcePrivate),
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

  @abstract
  def readAvailableData(self) -> None:
    """
    Qt's 'void QNmeaReader::readAvailableData()', an abstract method: a class
    built on QNmeaReader writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qnmeareader.html#readAvailableData
    """
