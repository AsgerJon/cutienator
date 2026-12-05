"""
QV4::Compiler::Class binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::Class to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class Class(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::Class: a plain Python object standing
  in front of one C++ QV4::Compiler::Class.

  C++ hands a QV4::Compiler::Class around as a copy, so every C++
  QV4::Compiler::Class behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Compiler::Class yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::Compiler::Class
  that Python can read are attributes, 4 in all: 'nameIndex',
  'constructorIndex', 'staticMethods', 'methods'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::Class::~Class()': the destructor: Python removes its
    C++ QV4::Compiler::Class by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::Class is created at the first use, not by
    'QV4::Compiler::Class(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::Class back gives a copy the ritual
    made for Python, in a new cute QV4::Compiler::Class.
  """

  #  The classes Qt writes inside QV4::Compiler::Class, each a class in here
  #  as in C++.

  class Method(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Class::Method: a plain Python object
    standing in front of one C++ QV4::Compiler::Class::Method.

    C++ hands a QV4::Compiler::Class::Method around as a copy, so every C++
    QV4::Compiler::Class::Method behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::Class::Method yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Class::Method that Python can read are attributes, 3 in
    all: 'nameIndex', 'type', 'functionIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Class::Method::~Method()': the destructor: Python
      removes its C++ QV4::Compiler::Class::Method by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Class::Method is created at the first use, not
      by 'QV4::Compiler::Class::Method(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Class::Method back gives a copy the
      ritual made for Python, in a new cute QV4::Compiler::Class::Method.
    """

    #  The enums Qt writes inside QV4::Compiler::Class::Method, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class Type(CuteNum):
      """
      The enum 'QV4::Compiler::Class::Method::Type' of Qt, with the 3 names
      Qt gives in it.
      """

      Regular = Kee[int](0)
      Getter = Kee[int](1)
      Setter = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Class::Method'

    #  Qt's '~QV4::Compiler::Class::Method()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Compiler::Class::Method behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler5Class6MethodD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Class::Method, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    nameIndex = Field()
    type = Field()
    functionIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameIndex.GET
    def _getNameIndex(self) -> int:
      """
      Reads Qt's data member 'uint QV4::Compiler::Class::Method::nameIndex'.
      """
      #  reads the data member uint QV4::Compiler::Class::Method::nameIndex
      return self.uglySide.call(
          'ritual_get_3QV48Compiler5Class6Method9nameIndex',
      )

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QV4::Compiler::Class::Method::Type
      QV4::Compiler::Class::Method::type'.
      """
      #  reads the data member Type QV4::Compiler::Class::Method::type
      return Class.Method.Type(self.uglySide.call(
          'ritual_get_3QV48Compiler5Class6Method4type',
      ))

    @functionIndex.GET
    def _getFunctionIndex(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::Compiler::Class::Method::functionIndex'.
      """
      #  reads the data member uint
      #      QV4::Compiler::Class::Method::functionIndex
      return self.uglySide.call(
          'ritual_get_3QV48Compiler5Class6Method13functionIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameIndex.SET
    def _setNameIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QV4::Compiler::Class::Method::nameIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nameIndex', value, int)
      #  writes the data member uint QV4::Compiler::Class::Method::nameIndex
      self.uglySide.call(
          'ritual_set_3QV48Compiler5Class6Method9nameIndex', value,
      )

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QV4::Compiler::Class::Method::Type
      QV4::Compiler::Class::Method::type'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, Class.Method.Type):
        raise TypeException('type', value, Class.Method.Type)
      #  writes the data member Type QV4::Compiler::Class::Method::type
      self.uglySide.call(
          'ritual_set_3QV48Compiler5Class6Method4type', value.value,
      )

    @functionIndex.SET
    def _setFunctionIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::Compiler::Class::Method::functionIndex'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('functionIndex', value, int)
      #  writes the data member uint
      #      QV4::Compiler::Class::Method::functionIndex
      self.uglySide.call(
          'ritual_set_3QV48Compiler5Class6Method13functionIndex', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Method:
      """
      Gives a new QV4::Compiler::Class::Method made by Qt's copy constructor:
      a C++ QV4::Compiler::Class::Method of its own, which Python owns,
      holding what this one holds.
      """
      return Class.Method(self)

    def __deepcopy__(self, memo: dict) -> Method:
      """As '__copy__': C++ copies a QV4::Compiler::Class::Method whole."""
      return Class.Method(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Class::Method::Method()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-class-method.html#Method
      """
      #  QV4::Compiler::Class::Method::Method()
      self._noteCreation(Class.Method, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler5Class6MethodC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Class.Method) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Class::Method::Method(const
      QV4::Compiler::Class::Method &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-class-method.html#Method

      Parameters
      ----------

      other : Class.Method
        Passed on as a value: Qt reads the C++ QV4::Compiler::Class::Method,
        which stays Python's own.
      """
      #  QV4::Compiler::Class::Method::Method(const
      #      QV4::Compiler::Class::Method &other)
      self._noteCreation(Class.Method, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler5Class6MethodC1ERKS2_',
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

  #  Qt's 'QList<QV4::Compiler::Class::Method>': the list of
  #  QV4::Compiler::Class::Method, which 'QList[Method]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QV4::Compiler::Class::Method.
  QList.createSpecialization(
      Method, 'value',
      make='ritual_list_make_QV4__Compiler__Class__Method',
      add='ritual_list_add_QV4__Compiler__Class__Method',
      size='ritual_list_size_QV4__Compiler__Class__Method',
      at='ritual_list_at_QV4__Compiler__Class__Method',
      drop='ritual_list_drop_QV4__Compiler__Class__Method',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::Class'

  #  Qt's '~QV4::Compiler::Class()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Compiler::Class behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler5ClassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::Class, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nameIndex = Field()
  constructorIndex = Field()
  staticMethods = Field()
  methods = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Compiler::Class::nameIndex'.
    """
    #  reads the data member uint QV4::Compiler::Class::nameIndex
    return self.uglySide.call('ritual_get_3QV48Compiler5Class9nameIndex')

  @constructorIndex.GET
  def _getConstructorIndex(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Compiler::Class::constructorIndex'.
    """
    #  reads the data member uint QV4::Compiler::Class::constructorIndex
    return self.uglySide.call(
        'ritual_get_3QV48Compiler5Class16constructorIndex',
    )

  @staticMethods.GET
  def _getStaticMethods(self) -> QList[Method]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Class::Method>
    QV4::Compiler::Class::staticMethods' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Class. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Method>
    #      QV4::Compiler::Class::staticMethods
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler5Class13staticMethods',
    )
    return QList[QV4.Compiler.Class.Method]._cuteInside(address, self)

  @methods.GET
  def _getMethods(self) -> QList[Method]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Class::Method>
    QV4::Compiler::Class::methods' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Class. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Method> QV4::Compiler::Class::methods
    address = self.uglySide.call('ritual_get_3QV48Compiler5Class7methods')
    return QList[QV4.Compiler.Class.Method]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Compiler::Class::nameIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member uint QV4::Compiler::Class::nameIndex
    self.uglySide.call('ritual_set_3QV48Compiler5Class9nameIndex', value)

  @constructorIndex.SET
  def _setConstructorIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Compiler::Class::constructorIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('constructorIndex', value, int)
    #  writes the data member uint QV4::Compiler::Class::constructorIndex
    self.uglySide.call(
        'ritual_set_3QV48Compiler5Class16constructorIndex', value,
    )

  @staticMethods.SET
  def _setStaticMethods(self, value: QList[Method]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Class::Method>
    QV4::Compiler::Class::staticMethods'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.Class.Method](value)
    if not isinstance(value, QList[QV4.Compiler.Class.Method]):
      raise TypeException(
          'staticMethods', value, QList[QV4.Compiler.Class.Method])
    #  writes the data member QList<Method>
    #      QV4::Compiler::Class::staticMethods
    self.uglySide.call(
        'ritual_set_3QV48Compiler5Class13staticMethods',
        self._valueOf(value),
    )

  @methods.SET
  def _setMethods(self, value: QList[Method]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Class::Method>
    QV4::Compiler::Class::methods'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.Class.Method](value)
    if not isinstance(value, QList[QV4.Compiler.Class.Method]):
      raise TypeException('methods', value, QList[QV4.Compiler.Class.Method])
    #  writes the data member QList<Method> QV4::Compiler::Class::methods
    self.uglySide.call(
        'ritual_set_3QV48Compiler5Class7methods', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Class:
    """
    Gives a new QV4::Compiler::Class made by Qt's copy constructor: a C++
    QV4::Compiler::Class of its own, which Python owns, holding what this one
    holds.
    """
    return Class(self)

  def __deepcopy__(self, memo: dict) -> Class:
    """As '__copy__': C++ copies a QV4::Compiler::Class whole."""
    return Class(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Compiler::Class::Class()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-class.html#Class
    """
    #  QV4::Compiler::Class::Class()
    self._noteCreation(Class, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler5ClassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Class) -> None:
    """
    Notes what was given, for Qt's 'QV4::Compiler::Class::Class(const
    QV4::Compiler::Class &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-class.html#Class

    Parameters
    ----------

    other : Class
      Passed on as a value: Qt reads the C++ QV4::Compiler::Class, which
      stays Python's own.
    """
    #  QV4::Compiler::Class::Class(const QV4::Compiler::Class &other)
    self._noteCreation(Class, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler5ClassC1ERKS1_',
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


#  Qt's 'QList<QV4::Compiler::Class>': the list of QV4::Compiler::Class,
#  which 'QList[Class]' gives. It is made here, so that there is one as soon
#  as there can be a QV4::Compiler::Class.
QList.createSpecialization(
    Class, 'value',
    make='ritual_list_make_QV4__Compiler__Class',
    add='ritual_list_add_QV4__Compiler__Class',
    size='ritual_list_size_QV4__Compiler__Class',
    at='ritual_list_at_QV4__Compiler__Class',
    drop='ritual_list_drop_QV4__Compiler__Class',
)
