"""
Qt3DCore::QAbstractFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qabstractfunctor.h, Qt 6.12.0. Changes made here are lost, save
#  'functor_cast', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QAbstractFunctor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QAbstractFunctor: a plain Python object
  standing in front of one C++ Qt3DCore::QAbstractFunctor.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAbstractFunctor that has a ritual and
  that Python can call so far, 1 name in all: 'id'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAbstractFunctor::~QAbstractFunctor()': the destructor:
    Python never removes a C++ Qt3DCore::QAbstractFunctor.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ Qt3DCore::QAbstractFunctor is created at the first use, not by
    'Qt3DCore::QAbstractFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAbstractFunctor.
  - Qt's template choosing a type at the call, 'functor_cast', is written by
    hand, in Python: the type is an argument after the functor, as
    'functor_cast<MyFunctor>(other)' is 'functor_cast(other, MyFunctor)'. It
    gives the functor where the functor is of the class and 'id' gives the
    number of the class for it, else None. A class of a program gives one
    number of its own from 'id', as Python's 'id(MyFunctor)', where C++
    writes 'QT3D_FUNCTOR(MyFunctor)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAbstractFunctor'

  #  A C++ Qt3DCore::QAbstractFunctor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAbstractFunctor'

  #  The functions Qt calls itself that Qt3DCore::QAbstractFunctor is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'id': (
          ('_ZNK8Qt3DCore16QAbstractFunctor2idEv',
           ('long long', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def id(self) -> int:
    """
    Qt's 'qintptr Qt3DCore::QAbstractFunctor::id() const', an abstract
    method: a class built on QAbstractFunctor writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qabstractfunctor.html#id

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractFunctor,
      as 'super().id()': Qt has no 'id' of its own to run.
    """
    #  qintptr Qt3DCore::QAbstractFunctor::id() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DCore::QAbstractFunctor has no 'id' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK8Qt3DCore16QAbstractFunctor2idEv')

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
    'Qt3DCore::QAbstractFunctor::QAbstractFunctor()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractfunctor.html#QAbstractFunctor
    """
    #  Qt3DCore::QAbstractFunctor::QAbstractFunctor()
    self._noteCreation(QAbstractFunctor, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16QAbstractFunctorC1Ev',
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

  @overload(object, type)
  def functor_cast(self, other: QAbstractFunctor, cls: type) -> Any:
    """
    Gives a functor back where it is one of a class, and None where it is
    not, as Qt's template 'const T
    *Qt3DCore::QAbstractFunctor::functor_cast<T>(const QAbstractFunctor
    *other) const': 'functor_cast<MyFunctor>(other)' is
    'functor_cast(other, MyFunctor)'. Written by hand, in Python, as
    Qt's.

    Qt compares the number 'other->id()' gives with the number of the
    class, which the 'id' of that class gives: C++ writes that 'id' with
    'QT3D_FUNCTOR(MyFunctor)'. So does Python: the functor is of the class
    where it is an object of it and its 'id' gives what the 'id' the
    class itself has gives for it. A class built on 'cls' that writes an
    'id' of its own is another class of functor, as in C++; one that
    writes none is of the class 'cls' still. A class whose 'id' is still
    to be written, as QAbstractFunctor itself, has no number, and no
    functor is of it alone. A class of a program gives one number of its
    own from 'id', as Python's 'id(MyFunctor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractfunctor.html#functor_cast

    Parameters
    ----------

    other : QAbstractFunctor
      The functor asked about. Qt takes no None here: C++ would read the
      'id' of no object.

    cls : type
      The class asked for: QAbstractFunctor or a class built on it, of Qt
      or of a program.

    Returns
    -------

    Any
      'other' itself, which Python has as its class already, or None.

    Raises
    ------

    TypeError
      'other' is no QAbstractFunctor, or 'cls' is no class built on
      QAbstractFunctor, which the C++ compiler refuses to cast to.
    """
    from worktoy.waitaminute import TypeException
    if not isinstance(other, QAbstractFunctor):
      raise TypeException('other', other, QAbstractFunctor)
    if not issubclass(cls, QAbstractFunctor):
      infoSpec = """Qt's 'Qt3DCore::QAbstractFunctor::functor_cast' casts
      to QAbstractFunctor or a class built on it, not to '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if not isinstance(other, cls):
      return None
    #  'other->id() == functorTypeId<T>()': the number of the class is
    #  what its own 'id' gives, here for 'other', which is of the class.
    declared = cls.id
    if isinstance(declared, AbstractCute):
      #  The 'id' of the class is still to be written: it gives no
      #  number, and no functor is of that class alone.
      return None
    number = declared(other)
    if other.id() == number:
      return other
    return None
