"""
Qt's function 'qReturnArg', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, CuteValue, MetaCute, Signal
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QMetaMethodReturnArgument


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(object)
  def qReturnArg(data: object) -> QMetaMethodReturnArgument:
    """
    Does what Qt's 'QTemplatedMetaMethodReturnArgument<T>
    qReturnArg<T>(T &data)' does: names the place for what a function Qt
    calls gives. It goes in front of the arguments of
    'QMetaObject.invokeMethod', 'QMetaMethod.invoke' and
    'QMetaMethod.invokeOnGadget'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#qReturnArg

    With a type
    -----------

    C++ names a variable, whose type says what is asked for, and reads it
    after the call. A number and a text of Python cannot be written into,
    so the type is named, and the value comes back beside the answer:

      done, total = QMetaObject.invokeMethod(
          item, 'add', qReturnArg(int), 3, 4)

    'object' asks for whatever the function gives, as Python has it. A
    function written in QML says no type unless its author did, so any may
    be asked for, and 'TypeError' is raised after the call where it gave
    something else.

    With an object
    --------------

    A cute object of a value class of Qt is written into, as in C++. It has
    to be of the very type the function gives; for a function written in
    QML that is a QVariant:

      answer = QVariant()
      done = QMetaObject.invokeMethod(
          item, 'add', qReturnArg(answer), 3, 4)

    Parameters
    ----------

    data : object
      The type: bool, int, float, str, bytes, list, dict, 'object', one of
      cutienator's sized numbers, an enumerating class or a class of Qt; or
      the object C++ writes into.

    Returns
    -------

    QMetaMethodReturnArgument
      What names the place. It holds the object.

    Raises
    ------

    TypeError
      'data' is neither: C++ could write nothing a program sees into a 5,
      and a QObject is never given as a value.
    """
    from . import QMetaMethodReturnArgument, QMetaType, QObject, QVariant
    named = isinstance(data, type) or CuteValue.baseOf(data) is not data
    if named or CuteValue.findKind(data) is not None:
      try:
        if CuteValue.isOfPython(CuteValue.baseOf(data)) and (
            CuteValue.findKind(data)[3] == CuteValue._pythonVariant):
          raise TypeError('%s is a class of Python' % (data,))
        Signal._typeNameOf(data)
      except TypeError as typeError:
        infoSpec = """No function of Qt gives a '%s'."""
        name = getattr(data, '__name__', data)
        raise TypeError(infoSpec % (name,)) from typeError
      made = QMetaMethodReturnArgument()
      made.__asked_type__ = data
      return made
    qtClass = getattr(type(data), '__qt_class__', None)
    if not isinstance(data, CuteMixin) or isinstance(data, QObject) or (
        not isinstance(qtClass, str)):
      infoSpec = """'qReturnArg' takes the type asked for, as
      'qReturnArg(int)', or an object of a value class of Qt to write into,
      as a QVariant, not %r."""
      raise TypeError(' '.join((infoSpec % (data,)).split()))
    #  The address first: it opens Qt's library of the class.
    address = data._addressAs(qtClass)
    typeId = QMetaType.fromType(type(data)).id()
    #  QTemplatedMetaMethodReturnArgument<T> qReturnArg(T &data)
    made = QMetaMethodReturnArgument._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_return_argument', typeId, address))
    made.__kept_place__ = data
    return made


qReturnArg = _Function.qReturnArg
