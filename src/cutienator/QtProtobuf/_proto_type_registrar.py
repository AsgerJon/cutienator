"""
QtProtobuf::ProtoTypeRegistrar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufregistration.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-26 (the ledger's P375), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ProtoTypeRegistrar(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtProtobuf::ProtoTypeRegistrar: a plain Python object
  standing in front of one C++ QtProtobuf::ProtoTypeRegistrar.

  C++ hands a QtProtobuf::ProtoTypeRegistrar around as a copy, so every C++
  QtProtobuf::ProtoTypeRegistrar behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtProtobuf::ProtoTypeRegistrar yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtProtobuf::ProtoTypeRegistrar::~ProtoTypeRegistrar()': the
    destructor: Python removes its C++ QtProtobuf::ProtoTypeRegistrar by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtProtobuf::ProtoTypeRegistrar is created by
    'QtProtobuf::ProtoTypeRegistrar(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtProtobuf::ProtoTypeRegistrar back gives a copy the
    ritual made for Python, in a new cute QtProtobuf::ProtoTypeRegistrar.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtProtobuf::ProtoTypeRegistrar'

  #  Qt's '~QtProtobuf::ProtoTypeRegistrar()'. Naming it makes this a value
  #  class: Python owns every C++ QtProtobuf::ProtoTypeRegistrar behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtProtobuf18ProtoTypeRegistrarD1Ev'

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

  def __copy__(self) -> ProtoTypeRegistrar:
    """
    Gives a new QtProtobuf::ProtoTypeRegistrar made by Qt's copy constructor:
    a C++ QtProtobuf::ProtoTypeRegistrar of its own, which Python owns,
    holding what this one holds.
    """
    return ProtoTypeRegistrar(self)

  def __deepcopy__(self, memo: dict) -> ProtoTypeRegistrar:
    """As '__copy__': C++ copies a QtProtobuf::ProtoTypeRegistrar whole."""
    return ProtoTypeRegistrar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ProtoTypeRegistrar) -> None:
    """
    Calls Qt's 'QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(const
    QtProtobuf::ProtoTypeRegistrar &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobuf-prototyperegistrar.html

    Parameters
    ----------

    other : ProtoTypeRegistrar
      Passed on as a value: Qt reads the C++ QtProtobuf::ProtoTypeRegistrar,
      which stays Python's own.
    """
    #  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(const
    #      QtProtobuf::ProtoTypeRegistrar &other)
    self._noteCreation(ProtoTypeRegistrar, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, initializer: int) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(QtProtobuf::
    RegisterFunction initializer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobuf-prototyperegistrar.html

    Parameters
    ----------

    initializer : int
      The address of a 'void (*)()', which no cute class stands for, as a
      number: an int, passed on as it is.

    Raises
    ------

    ValueError
      It is 0: Qt calls what lies there without a look, as the next message
      is looked for by its name. None is refused for that as well (by hand on
      2026-12-26, the ledger's P375).
    """
    if not initializer:
      infoSpec = """The address of a function is not 0: Qt calls it without
      a look."""
      raise ValueError(' '.join(infoSpec.split()))
    #  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(QtProtobuf::
    #      RegisterFunction initializer)
    self._noteCreation(ProtoTypeRegistrar, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1EPFvvE',
        self._anAddress(initializer),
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
