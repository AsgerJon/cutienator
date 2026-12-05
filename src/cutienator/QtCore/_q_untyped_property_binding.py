"""
QUntypedPropertyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaType, QPropertyBindingError
  from . import QPropertyBindingSourceLocation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QPropertyBindingSourceLocation = WAIT['QPropertyBindingSourceLocation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUntypedPropertyBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUntypedPropertyBinding: a plain Python object
  standing in front of one C++ QUntypedPropertyBinding.

  C++ hands a QUntypedPropertyBinding around as a copy, so every C++
  QUntypedPropertyBinding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUntypedPropertyBinding that has a ritual and that
  Python can call so far, 3 names in all: 'isNull', 'error', 'valueMetaType'.
  It can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QUntypedPropertyBinding that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QUntypedPropertyBinding::QUntypedPropertyBinding(QUntypedPropertyBinding
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QUntypedPropertyBinding &QUntypedPropertyBinding::operator=(const
    QUntypedPropertyBinding &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QUntypedPropertyBinding
    &QUntypedPropertyBinding::operator=(QUntypedPropertyBinding &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QUntypedPropertyBinding::~QUntypedPropertyBinding()': the
    destructor: Python removes its C++ QUntypedPropertyBinding by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QUntypedPropertyBinding is created at the first use, not by
    'QUntypedPropertyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUntypedPropertyBinding back gives a copy the ritual
    made for Python, in a new cute QUntypedPropertyBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUntypedPropertyBinding'

  #  Qt's '~QUntypedPropertyBinding()'. Naming it makes this a value class:
  #  Python owns every C++ QUntypedPropertyBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QUntypedPropertyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUntypedPropertyBinding, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QPropertyBindingPrivatePtr:
    """
    Reads Qt's data member 'QPropertyBindingPrivatePtr
    QUntypedPropertyBinding::d' in place: what it gives stands for the member
    itself, and a change made through it changes this
    QUntypedPropertyBinding. It keeps this object alive while it is held.
    """
    #  reads the data member QPropertyBindingPrivatePtr
    #      QUntypedPropertyBinding::d
    address = self.uglySide.call('ritual_get_23QUntypedPropertyBinding1d')
    from . import QPropertyBindingPrivatePtr
    return QPropertyBindingPrivatePtr._cuteInside(address, self)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QUntypedPropertyBinding::isNull() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html#isNull
    """
    #  bool QUntypedPropertyBinding::isNull() const
    return self.uglySide.call('ritual_ZNK23QUntypedPropertyBinding6isNullEv')

  def error(self) -> QPropertyBindingError:
    """
    Calls Qt's 'QPropertyBindingError QUntypedPropertyBinding::error()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedpropertybinding.html#error

    Returns
    -------

    QPropertyBindingError
      A new cute QPropertyBindingError around the copy Qt gave back. Python
      owns it.
    """
    #  QPropertyBindingError QUntypedPropertyBinding::error() const
    address = self.uglySide.call(
        'ritual_ZNK23QUntypedPropertyBinding5errorEv',
    )
    from . import QPropertyBindingError
    return QPropertyBindingError._cuteOwning(address)

  def valueMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QUntypedPropertyBinding::valueMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html#valueMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QUntypedPropertyBinding::valueMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK23QUntypedPropertyBinding13valueMetaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPropertyBindingPrivatePtr) -> None:
    """
    Writes Qt's data member 'QPropertyBindingPrivatePtr
    QUntypedPropertyBinding::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPropertyBindingPrivatePtr
    if not isinstance(value, QPropertyBindingPrivatePtr):
      raise TypeException('d', value, QPropertyBindingPrivatePtr)
    #  writes the data member QPropertyBindingPrivatePtr
    #      QUntypedPropertyBinding::d
    self.uglySide.call(
        'ritual_set_23QUntypedPropertyBinding1d', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUntypedPropertyBinding:
    """
    Gives a new QUntypedPropertyBinding made by Qt's copy constructor: a C++
    QUntypedPropertyBinding of its own, which Python owns, holding what this
    one holds.
    """
    return QUntypedPropertyBinding(self)

  def __deepcopy__(self, memo: dict) -> QUntypedPropertyBinding:
    """As '__copy__': C++ copies a QUntypedPropertyBinding whole."""
    return QUntypedPropertyBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QUntypedPropertyBinding::QUntypedPropertyBinding()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html
    """
    #  QUntypedPropertyBinding::QUntypedPropertyBinding()
    self._noteCreation(QUntypedPropertyBinding, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QUntypedPropertyBindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUntypedPropertyBinding) -> None:
    """
    Notes what was given, for Qt's
    'QUntypedPropertyBinding::QUntypedPropertyBinding(const
    QUntypedPropertyBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html

    Parameters
    ----------

    other : QUntypedPropertyBinding
      Passed on as a value: Qt reads the C++ QUntypedPropertyBinding, which
      stays Python's own.
    """
    #  QUntypedPropertyBinding::QUntypedPropertyBinding(const
    #      QUntypedPropertyBinding &other)
    self._noteCreation(QUntypedPropertyBinding, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QUntypedPropertyBindingC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QMetaType, int, object, QPropertyBindingSourceLocation)
  @overload(QMetaType, NoneType, object, QPropertyBindingSourceLocation)
  def __init__(
      self,
      metaType: QMetaType,
      vtable: Optional[int],
      function: object,
      location: QPropertyBindingSourceLocation,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QUntypedPropertyBinding::QUntypedPropertyBinding(QMetaType metaType,
    const BindingFunctionVTable *vtable, void *function, const
    QPropertyBindingSourceLocation &location)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    vtable : Optional[int]
      The address of a 'QUntypedPropertyBinding::BindingFunctionVTable',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    function : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    location : QPropertyBindingSourceLocation
      Passed on as a value: Qt reads the C++ QPropertyBindingSourceLocation,
      which stays Python's own.
    """
    #  QUntypedPropertyBinding::QUntypedPropertyBinding(QMetaType metaType,
    #      const BindingFunctionVTable *vtable, void *function, const
    #      QPropertyBindingSourceLocation &location)
    function = self._memoryOf(function, None, True)
    self._noteCreation(QUntypedPropertyBinding, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN23QUntypedPropertyBindingC1E9QMetaTypePKN9QtPrivate21Bind'
        'ingFunctionVTableEPvRK30QPropertyBindingSourceLocation',
        self._valueOf(metaType), vtable, function[0],
        self._valueOf(location),
    ))

  @overload(object)
  def __init__(self, priv: object) -> None:
    """
    Notes what was given, for Qt's
    'QUntypedPropertyBinding::QUntypedPropertyBinding(void *priv)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedpropertybinding.html

    Parameters
    ----------

    priv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  QUntypedPropertyBinding::QUntypedPropertyBinding(void *priv)
    priv = self._memoryOf(priv, None, True)
    self._noteCreation(QUntypedPropertyBinding, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QUntypedPropertyBindingC1EPv', priv[0],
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
