"""
QQmlAbstractGrpcChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpcQuick/qqmlabstractgrpcchannel.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', whose docstring and message were written by hand on
#  2026-12-12, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGrpc import QAbstractGrpcChannel

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAbstractGrpcChannel(QObject):
  """
  The cute side of Qt's QQmlAbstractGrpcChannel: a plain Python object
  standing in front of one C++ QQmlAbstractGrpcChannel.

  It is built on the cute 'QObject', as Qt's QQmlAbstractGrpcChannel is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlAbstractGrpcChannel that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr', 'channel'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlAbstractGrpcChannel::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlAbstractGrpcChannel::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlAbstractGrpcChannel::~QQmlAbstractGrpcChannel()': the
    destructor: Python never removes a C++ QQmlAbstractGrpcChannel.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 5 not a gap; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QQmlAbstractGrpcChannel is created at the first use, not by
    'QQmlAbstractGrpcChannel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlAbstractGrpcChannel.
  - Qt tells when it has removed the C++ QQmlAbstractGrpcChannel. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlAbstractGrpcChannel that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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
    Calls Qt's 'QString QQmlAbstractGrpcChannel::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#tr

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
    #  QString QQmlAbstractGrpcChannel::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtGrpcQuick', 'ritual_ZN23QQmlAbstractGrpcChannel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAbstractGrpcChannel'

  #  A C++ QQmlAbstractGrpcChannel Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlAbstractGrpcChannel'

  #  The functions Qt calls itself that QQmlAbstractGrpcChannel is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'channel': (
          'std::shared_ptr<QAbstractGrpcChannel> '
          'QQmlAbstractGrpcChannel::channel() const',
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
    Calls Qt's 'const QMetaObject *QQmlAbstractGrpcChannel::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlAbstractGrpcChannel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractGrpcChannel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def channel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Calls Qt's 'std::shared_ptr<QAbstractGrpcChannel>
    QQmlAbstractGrpcChannel::channel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#channel

    Returns
    -------

    Optional[QAbstractGrpcChannel]
      The cute object the std::shared_ptr<QAbstractGrpcChannel> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QAbstractGrpcChannel>
    #      QQmlAbstractGrpcChannel::channel() const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractGrpcChannel7channelEv',
    )
    from ..QtGrpc import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteShared(
        address,
        'QtGrpcQuick',
        'QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel')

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
    Qt's 'QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel(QObject *parent)':
    the class is abstract, and its Cute++ class does not fill in 'channel',
    the one function Qt leaves open, which gives a
    'std::shared_ptr<QAbstractGrpcChannel>': 'CuteMixin._handBack' has no
    kind yet that hands C++ a shared pointer a function of Python gives back.

    The road, which needs a file this one is not: a kind 'shared' in
    'CuteMixin._handBack' (src/cutienator/cute/_cute_mixin.py), handing C++
    the address of the copy of the pointer the cute object given back holds,
    as 'CuteMixin._sharedOf' gives it, its third place naming the class and
    the tag of the rituals of the pointer, here 'QtGrpc:QAbstractGrpcChannel'
    and 'QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel', whose
    'ritual_share_' and 'ritual_drop_' are built already. Then, in files of
    this class alone: in its ritual file, by hand, 'channel' in
    CuteQQmlAbstractGrpcChannel, copying the pointer handed back, and the
    constructor 'ritual_ZN23QQmlAbstractGrpcChannelC1EP7QObject' with its
    sigil; here, 'channel' into '__virtual_functions__', out of
    '__virtual_left_out__', as worktoy's abstract method, and this function.
    Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QQmlAbstractGrpcChannel.__init__' has no cute function yet. Qt's "
        "'QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel(QObject "
        "*parent)': the class is abstract, and its Cute++ class does not "
        "fill in 'channel', which gives a shared pointer no kind of "
        "'CuteMixin' hands back yet; see the docstring.")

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
