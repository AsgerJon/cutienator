"""
QSSGSceneDesc::PropertyCall binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost, save 'set', written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
#
#  Qt means QSSGSceneDesc::PropertyCall to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DObject = WAIT['QQuick3DObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PropertyCall(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::PropertyCall: a plain Python object
  standing in front of one C++ QSSGSceneDesc::PropertyCall.

  What exists
  -----------

  Every function of Qt's QSSGSceneDesc::PropertyCall that has a ritual and
  that Python can call so far, 2 names in all: 'set', 'get'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::PropertyCall::~PropertyCall()': the destructor:
    Python never removes a C++ QSSGSceneDesc::PropertyCall.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::PropertyCall is created at the first use, not by
    'QSSGSceneDesc::PropertyCall(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGSceneDesc::PropertyCall.
  - A class of a program built on QSSGSceneDesc::PropertyCall writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::PropertyCall'

  #  A C++ QSSGSceneDesc::PropertyCall Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGSceneDesc_PropertyCall'

  #  The functions Qt calls itself that QSSGSceneDesc::PropertyCall is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'get': (
          'bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &, '
          'const void **) const',
      ),
  }

  #  The functions Qt calls itself that QSSGSceneDesc::PropertyCall is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'set': (
          ('_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcPKv',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick3D:QQuick3DObject'),
               ('address', 'chars', ''),
               ('address', 'memory', ''),
           )),
          ('_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcRK8QVa'
           'riant',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick3D:QQuick3DObject'),
               ('address', 'chars', ''),
               ('address', 'value', 'QtCore:QVariant'),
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

  @overload(QQuick3DObject, object)
  @abstract
  def get(self, a0: QQuick3DObject, a1: object) -> bool:
    """
    Qt's 'bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &a0,
    const void **a1) const', an abstract method: a class built on
    PropertyCall writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-propertycall.html#get

    Parameters
    ----------

    a0 : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """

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
    'QSSGSceneDesc::PropertyCall::PropertyCall()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-propertycall.html#PropertyCall
    """
    #  QSSGSceneDesc::PropertyCall::PropertyCall()
    self._noteCreation(PropertyCall, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc12PropertyCallC1Ev',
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

  @overload(object, str, object)
  @overload(object, NoneType, object)
  @abstract
  def set(self, a0: QQuick3DObject, a1: Optional[str], a2: object) -> bool:
    """
    Qt's 'bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const
    char *a1, const QVariant &a2)' and 'bool
    QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char *a1,
    const void *a2)', two abstract methods declared here as one, by hand: a
    class built on PropertyCall writes it, and Qt calls what it wrote, with
    either. A class that waits and an address are both written 'object' in
    a signature of an abstract method, so the two signatures of
    ClassGenerator are one, which worktoy refuses twice. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-propertycall.html#set

    Parameters
    ----------

    a0 : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : Optional[str]
      The text Qt hands as C has it, up to its zero byte, read as UTF-8. None
      where Qt hands no text.

    a2 : object
      Where Qt hands a QVariant, a cute QVariant: Qt reads the C++ QVariant,
      which stays Python's own. Where Qt hands an address, a whole number, as
      a 'c_void_p' of ctypes holds it, or None where Qt hands no address.
    """
