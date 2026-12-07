"""
QCtfLib binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QCtfLib to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QCtfTracePointEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCtfTracePointEvent = WAIT['QCtfTracePointEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCtfLib(QObject):
  """
  The cute side of Qt's QCtfLib: a plain Python object standing in front of
  one C++ QCtfLib.

  It is built on the cute 'QObject', as Qt's QCtfLib is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCtfLib that has a ritual and that Python can call
  so far, 7 names in all: 'metaObject', 'tr', 'tracepointEnabled',
  'doTracepoint', 'sessionEnabled', 'initializeTracepoint', 'shutdown'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCtfLib::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QCtfLib::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QCtfLib::~QCtfLib()': the destructor: Python never removes a C++
    QCtfLib.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QCtfLib is created at the first use, not by 'QCtfLib(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCtfLib.
  - Qt tells when it has removed the C++ QCtfLib. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A class of a program built on QCtfLib writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QCtfLib::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCtfLib::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QCtfLib2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCtfLib'

  #  A C++ QCtfLib Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCtfLib'

  #  The functions Qt calls itself that QCtfLib is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'tracepointEnabled': (
          ('_ZN7QCtfLib17tracepointEnabledERK19QCtfTracePointEvent',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QCtfTracePointEvent'),
           )),
      ),
      'doTracepoint': (
          ('_ZN7QCtfLib12doTracepointERK19QCtfTracePointEventRK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QCtfTracePointEvent'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'sessionEnabled': (
          ('_ZN7QCtfLib14sessionEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'initializeTracepoint': (
          ('_ZN7QCtfLib20initializeTracepointERK19QCtfTracePointEvent',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QCtfTracePointEvent'),
           )),
      ),
      'shutdown': (
          ('_ZN7QCtfLib8shutdownEPb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'number given back', 'bool'),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCtfLib::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCtfLib::metaObject() const
    address = self.uglySide.call('ritual_ZNK7QCtfLib10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QCtfLib::QCtfLib(QObject *parent)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#QCtfLib

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QCtfLib::QCtfLib(QObject *parent)
    self._noteCreation(QCtfLib, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QCtfLibC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QCtfTracePointEvent)
  @abstract
  def tracepointEnabled(self, point: QCtfTracePointEvent) -> bool:
    """
    Qt's 'bool QCtfLib::tracepointEnabled(const QCtfTracePointEvent &point)',
    an abstract method: a class built on QCtfLib writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#tracepointEnabled

    Parameters
    ----------

    point : QCtfTracePointEvent
      Passed on as a value: Qt reads the C++ QCtfTracePointEvent, which stays
      Python's own.
    """

  @overload(QCtfTracePointEvent, QByteArray)
  @abstract
  def doTracepoint(
      self,
      point: QCtfTracePointEvent,
      arr: QByteArray,
  ) -> None:
    """
    Qt's 'void QCtfLib::doTracepoint(const QCtfTracePointEvent &point, const
    QByteArray &arr)', an abstract method: a class built on QCtfLib writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#doTracepoint

    Parameters
    ----------

    point : QCtfTracePointEvent
      Passed on as a value: Qt reads the C++ QCtfTracePointEvent, which stays
      Python's own.

    arr : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @abstract
  def sessionEnabled(self) -> bool:
    """
    Qt's 'bool QCtfLib::sessionEnabled()', an abstract method: a class built
    on QCtfLib writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#sessionEnabled
    """

  @overload(object)
  @abstract
  def initializeTracepoint(
      self,
      point: QCtfTracePointEvent,
  ) -> Optional[int]:
    """
    Qt's 'QCtfTracePointPrivate *QCtfLib::initializeTracepoint(const
    QCtfTracePointEvent &point)', an abstract method: a class built on
    QCtfLib writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#initializeTracepoint

    Parameters
    ----------

    point : QCtfTracePointEvent
      Passed on as a value: Qt reads the C++ QCtfTracePointEvent, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @abstract
  def shutdown(self) -> bool:
    """
    Qt's 'void QCtfLib::shutdown(bool *shutdown)', an abstract method: a
    class built on QCtfLib writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qctflib.html#shutdown

    Returns
    -------

    bool
      The number Qt takes back for 'shutdown', written nowhere where Qt hands
      no place for it.
    """
