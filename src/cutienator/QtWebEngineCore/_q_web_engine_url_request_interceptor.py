"""
QWebEngineUrlRequestInterceptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineurlrequestinterceptor.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QWebEngineUrlRequestInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWebEngineUrlRequestInfo = WAIT['QWebEngineUrlRequestInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineUrlRequestInterceptor(QObject):
  """
  The cute side of Qt's QWebEngineUrlRequestInterceptor: a plain Python
  object standing in front of one C++ QWebEngineUrlRequestInterceptor.

  It is built on the cute 'QObject', as Qt's QWebEngineUrlRequestInterceptor
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEngineUrlRequestInterceptor that has a ritual
  and that Python can call so far, 3 names in all: 'metaObject', 'tr',
  'interceptRequest'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEngineUrlRequestInterceptor::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QWebEngineUrlRequestInterceptor::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QWebEngineUrlRequestInterceptor::~QWebEngineUrlRequestInterceptor()':
    the destructor: Python never removes a C++
    QWebEngineUrlRequestInterceptor.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineUrlRequestInterceptor is created by
    'QWebEngineUrlRequestInterceptor(...)' at once, as Qt watches it from
    then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineUrlRequestInterceptor.
  - Qt tells when it has removed the C++ QWebEngineUrlRequestInterceptor.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QWebEngineUrlRequestInterceptor::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinterceptor.html#tr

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
    #  QString QWebEngineUrlRequestInterceptor::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN31QWebEngineUrlRequestInterceptor2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineUrlRequestInterceptor'

  #  A C++ QWebEngineUrlRequestInterceptor Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebEngineUrlRequestInterceptor'

  #  The functions Qt calls itself that QWebEngineUrlRequestInterceptor is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'interceptRequest': (
          ('_ZN31QWebEngineUrlRequestInterceptor16interceptRequestER24QWebE'
           'ngineUrlRequestInfo',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWebEngineCore:QWebEngineUrlRequestInfo'),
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
    Calls Qt's 'const QMetaObject
    *QWebEngineUrlRequestInterceptor::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinterceptor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEngineUrlRequestInterceptor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QWebEngineUrlRequestInterceptor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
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
  def __init__(self, p: Optional[QObject] = None) -> None:
    """
    Calls Qt's
    'QWebEngineUrlRequestInterceptor::QWebEngineUrlRequestInterceptor(QObject
    *p)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinterceptor.html

    Parameters
    ----------

    p : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineUrlRequestInterceptor::QWebEngineUrlRequestInterceptor(
    #      QObject *p)
    self._noteCreation(
        QWebEngineUrlRequestInterceptor, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineUrlRequestInterceptorC1EP7QObject',
            self._addressOf(p),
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

  @overload(QWebEngineUrlRequestInfo)
  @AbstractCute
  def interceptRequest(self, info: QWebEngineUrlRequestInfo) -> None:
    """
    Qt's 'void QWebEngineUrlRequestInterceptor::interceptRequest(
    QWebEngineUrlRequestInfo &info)', an abstract method: a class built on
    QWebEngineUrlRequestInterceptor writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinterceptor.html

    Parameters
    ----------

    info : QWebEngineUrlRequestInfo
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWebEngineUrlRequestInterceptor, as 'super().interceptRequest(info)':
      Qt has no 'interceptRequest' of its own to run.
    """
    #  void QWebEngineUrlRequestInterceptor::interceptRequest(
    #      QWebEngineUrlRequestInfo &info)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QWebEngineUrlRequestInterceptor has no
      'interceptRequest' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QWebEngineUrlRequestInterceptor16interceptRequestER24QW'
        'ebEngineUrlRequestInfo',
        self._addressOf(info),
    )
