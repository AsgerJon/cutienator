"""
QSSGSceneDesc::PropertyCall binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::PropertyCall to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  that Python can call so far, 2 names in all: 'set', 'get'. None can be made
  from Python: one comes out of a function of another class that gives one
  back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::PropertyCall::~PropertyCall()': the destructor:
    Python never removes a C++ QSSGSceneDesc::PropertyCall.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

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
  - Each name of Qt's QSSGSceneDesc::PropertyCall that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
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

  #  The functions Qt calls itself that QSSGSceneDesc::PropertyCall is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'set': (
          'bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &, const '
          'char *, const void *)',
          'bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &, const '
          'char *, const QVariant &)',
      ),
      'get': (
          'bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &, '
          'const void **) const',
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
  def get(self, a0: QQuick3DObject, a1: object) -> bool:
    """
    Calls Qt's 'bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject
    &a0, const void **a1) const'.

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
    #  bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &a0, const
    #      void **a1) const
    a1 = self._memoryOf(a1, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK13QSSGSceneDesc12PropertyCall3getERK14QQuick3DObjectPPKv',
        self._addressOf(a0), a1[0],
    )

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSSGSceneDesc::PropertyCall::PropertyCall()': the class is
    abstract, so C++ cannot make one, and the C++ class of ours does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QSSGSceneDesc.PropertyCall.__init__' has no cute function yet. "
        "Qt's 'QSSGSceneDesc::PropertyCall::PropertyCall()': the class is "
        "abstract, so C++ cannot make one, and the C++ class of ours does "
        "not fill in every function it leaves open.")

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

  @overload(QQuick3DObject, str, QVariant)
  @overload(QQuick3DObject, NoneType, QVariant)
  def set(self, a0: QQuick3DObject, a1: Optional[str], a2: QVariant) -> bool:
    """
    Calls Qt's 'bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0,
    const char *a1, const QVariant &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-propertycall.html#set

    Parameters
    ----------

    a0 : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    a2 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char
    #      *a1, const QVariant &a2)
    return self.uglySide.call(
        'ritual_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcRK8'
        'QVariant',
        self._addressOf(a0), self._bytesOf(a1), self._valueOf(a2),
    )

  @overload(QQuick3DObject, str, object)
  @overload(QQuick3DObject, NoneType, object)
  def set(self, a0: QQuick3DObject, a1: Optional[str], a2: object) -> bool:
    """
    Calls Qt's 'bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0,
    const char *a1, const void *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-propertycall.html#set

    Parameters
    ----------

    a0 : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    a2 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char
    #      *a1, const void *a2)
    a2 = self._memoryOf(a2, None, False)
    return self.uglySide.call(
        'ritual_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcPKv',
        self._addressOf(a0), self._bytesOf(a1), a2[0],
    )
