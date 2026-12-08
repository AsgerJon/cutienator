"""
Qt3DCore::QOpenGLInformationService binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qopenglinformationservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::QOpenGLInformationService to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QSurfaceFormat

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLInformationService(Qt3DCore.QAbstractServiceProvider):
  """
  The cute side of Qt's Qt3DCore::QOpenGLInformationService: a plain Python
  object standing in front of one C++ Qt3DCore::QOpenGLInformationService.

  It is built on the cute 'Qt3DCore::QAbstractServiceProvider', as Qt's
  Qt3DCore::QOpenGLInformationService is built on Qt's
  Qt3DCore::QAbstractServiceProvider, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QOpenGLInformationService that has a
  ritual and that Python can call so far, 3 names in all: 'metaObject', 'tr',
  'format'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QOpenGLInformationService::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    Qt3DCore::QOpenGLInformationService::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::QOpenGLInformationService is created at the first use,
    not by 'Qt3DCore::QOpenGLInformationService(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QOpenGLInformationService.
  - Qt tells when it has removed the C++ Qt3DCore::QOpenGLInformationService.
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
    Calls Qt's 'QString Qt3DCore::QOpenGLInformationService::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qopenglinformationservice.html#tr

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
    #  QString Qt3DCore::QOpenGLInformationService::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore25QOpenGLInformationService2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QOpenGLInformationService'

  #  What C++ makes a Qt3DCore::QOpenGLInformationService of, unasked, where
  #  a Qt3DCore::QOpenGLInformationService is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DCore::QOpenGLInformationService is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('str', 'Qt3DCore.QOpenGLInformationServicePrivate',)

  #  A C++ Qt3DCore::QOpenGLInformationService Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QOpenGLInformationService'

  #  The functions Qt calls itself that Qt3DCore::QOpenGLInformationService
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'format': (
          ('_ZNK8Qt3DCore25QOpenGLInformationService6formatEv',
           ('address', 'value', 'QtGui:QSurfaceFormat'),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DCore::QOpenGLInformationService::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qopenglinformationservice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QOpenGLInformationService::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore25QOpenGLInformationService10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def format(self) -> QSurfaceFormat:
    """
    Qt's 'QSurfaceFormat Qt3DCore::QOpenGLInformationService::format()
    const', an abstract method: a class built on QOpenGLInformationService
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qopenglinformationservice.html#format

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.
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
  @overload(str)
  def __init__(self, description: str = '') -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QOpenGLInformationService::QOpenGLInformationService(const
    QString &description)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qopenglinformationservice.html

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  Qt3DCore::QOpenGLInformationService::QOpenGLInformationService(const
    #      QString &description)
    self._noteCreation(QOpenGLInformationService, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore25QOpenGLInformationServiceC1ERK7QString',
        description,
    ))

  @overload(WAIT['Qt3DCore.QOpenGLInformationServicePrivate'])
  def __init__(self, dd: Qt3DCore.QOpenGLInformationServicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QOpenGLInformationService::QOpenGLInformationService(
    QOpenGLInformationServicePrivate &dd)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qopenglinformationservice.html

    Parameters
    ----------

    dd : Qt3DCore.QOpenGLInformationServicePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  Qt3DCore::QOpenGLInformationService::QOpenGLInformationService(
    #      QOpenGLInformationServicePrivate &dd)
    self._noteCreation(QOpenGLInformationService, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore25QOpenGLInformationServiceC1ERNS_32QOpenGLInfor'
        'mationServicePrivateE',
        self._addressOf(dd),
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
