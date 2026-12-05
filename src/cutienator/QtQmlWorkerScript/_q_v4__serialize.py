"""
QV4::Serialize binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qv4serialize_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QV4::Serialize to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQml import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Serialize(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Serialize: a plain Python object standing in
  front of one C++ QV4::Serialize.

  C++ hands a QV4::Serialize around as a copy, so every C++ QV4::Serialize
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::Serialize that has a ritual and that Python can
  call so far, 1 name in all: 'deserialize'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Serialize::~Serialize()': the destructor: Python removes its
    C++ QV4::Serialize by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet; 1 Qt's library has no name for it, and its code in Qt's source
  does not compile apart from its file; 1 leans on 'QV4.

  What to expect
  --------------

  - The C++ QV4::Serialize is created at the first use, not by
    'QV4::Serialize(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Serialize back gives a copy the ritual made for
    Python, in a new cute QV4::Serialize.
  - Each name of Qt's QV4::Serialize that has no cute function yet,
    'serialize', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray, WAIT['QV4.ExecutionEngine'])
  @overload(QByteArray, NoneType)
  def deserialize(
      data: QByteArray,
      engine: Optional[QV4.ExecutionEngine],
  ) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Serialize::deserialize(const QByteArray
    &a0, ExecutionEngine *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-serialize.html#deserialize

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ReturnedValue QV4::Serialize::deserialize(const QByteArray &a0,
    #      ExecutionEngine *a1)
    return Rituals.callFrom(
        'QtQmlWorkerScript',
        'ritual_ZN3QV49Serialize11deserializeERK10QByteArrayPNS_15Execution'
        'EngineE',
        CuteMixin._valueOf(data), CuteMixin._addressOf(engine),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Serialize'

  #  Qt's '~QV4::Serialize()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::Serialize behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV49SerializeD1Ev'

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

  def __copy__(self) -> Serialize:
    """
    Gives a new QV4::Serialize made by Qt's copy constructor: a C++
    QV4::Serialize of its own, which Python owns, holding what this one
    holds.
    """
    return Serialize(self)

  def __deepcopy__(self, memo: dict) -> Serialize:
    """As '__copy__': C++ copies a QV4::Serialize whole."""
    return Serialize(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Serialize::Serialize()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-serialize.html#Serialize
    """
    #  QV4::Serialize::Serialize()
    self._noteCreation(Serialize, lambda: Rituals.callFrom(
        'QtQmlWorkerScript', 'ritual_ZN3QV49SerializeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Serialize) -> None:
    """
    Notes what was given, for Qt's 'QV4::Serialize::Serialize(const
    QV4::Serialize &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-serialize.html#Serialize

    Parameters
    ----------

    other : Serialize
      Passed on as a value: Qt reads the C++ QV4::Serialize, which stays
      Python's own.
    """
    #  QV4::Serialize::Serialize(const QV4::Serialize &other)
    self._noteCreation(Serialize, lambda: Rituals.callFrom(
        'QtQmlWorkerScript', 'ritual_ZN3QV49SerializeC1ERKS0_',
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
  def serialize(*__, **_) -> Never:
    """
    - Qt's 'void QV4::Serialize::serialize(QByteArray &a0, const Value &a1,
      ExecutionEngine *a2)': Qt's library has no name for it, and its code in
      Qt's source does not compile apart from its file: member access into
      incomplete type 'QV4::Heap::RegExp'.
    - Qt's 'QByteArray QV4::Serialize::serialize(const Value &a0,
      ExecutionEngine *a1)': leans on 'QV4::Serialize::serialize(QByteArray&,
      QV4::Value const&, QV4::ExecutionEngine*)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Serialize.serialize' has no cute function yet. Qt's 'void "
        "QV4::Serialize::serialize(QByteArray &a0, const Value &a1, "
        "ExecutionEngine *a2)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'QV4::Heap::RegExp'. Qt's 'QByteArray "
        "QV4::Serialize::serialize(const Value &a0, ExecutionEngine *a1)': "
        "leans on 'QV4::Serialize::serialize(QByteArray&, QV4::Value "
        "const&, QV4::ExecutionEngine*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
