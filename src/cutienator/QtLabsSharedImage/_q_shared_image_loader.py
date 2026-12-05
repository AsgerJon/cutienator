"""
QSharedImageLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsSharedImage/6.12.0/QtLabsSharedImage/private/qsharedimageloader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSharedImageLoader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QObject
  from ..QtGui import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSharedImageLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSharedImageLoader: a plain Python object standing in
  front of one C++ QSharedImageLoader.

  What exists
  -----------

  Every function of Qt's QSharedImageLoader that has a ritual and that Python
  can call so far, 6 names in all: 'metaObject', 'tr', 'd_func', 'load',
  'loadFile', 'key'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSharedImageLoader::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSharedImageLoader::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QSharedImageLoaderPrivate *QSharedImageLoader::d_func()
    const': takes in Python what 'QSharedImageLoaderPrivate
    *QSharedImageLoader::d_func()' takes.
  - Qt's 'void QSharedImageLoader::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QSharedImageLoader::~QSharedImageLoader()': the destructor: Python
    never removes a C++ QSharedImageLoader.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSharedImageLoader is created at the first use, not by
    'QSharedImageLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSharedImageLoader.
  - Qt tells when it has removed the C++ QSharedImageLoader. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QSharedImageLoader, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QSharedImageLoader::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QSharedImageLoader::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#tr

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
    #  QString QSharedImageLoader::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtLabsSharedImage', 'ritual_ZN18QSharedImageLoader2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSharedImageLoader'

  #  What C++ makes a QSharedImageLoader of, unasked, where a
  #  QSharedImageLoader is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSharedImageLoader is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QSharedImageLoader Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSharedImageLoader'

  #  The functions Qt calls itself that QSharedImageLoader is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'loadFile': (
          'QImage QSharedImageLoader::loadFile(const QString &, '
          'ImageParameters *)',
      ),
      'key': (
          'QString QSharedImageLoader::key(const QString &, '
          'ImageParameters *)',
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
    Calls Qt's 'const QMetaObject *QSharedImageLoader::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSharedImageLoader::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QSharedImageLoader10metaObjectEv',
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
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QSharedImageLoader::QSharedImageLoader(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsharedimageloader.html#QSharedImageLoader

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSharedImageLoader::QSharedImageLoader(QObject *parent)
    self._noteCreation(QSharedImageLoader, lambda: Rituals.callFrom(
        'QtLabsSharedImage', 'ritual_ZN18QSharedImageLoaderC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QSharedImageLoaderPrivate *QSharedImageLoader::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSharedImageLoaderPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QSharedImageLoaderPrivate *QSharedImageLoader::d_func()
    return self.uglySide.call('ritual_ZN18QSharedImageLoader6d_funcEv')

  @overload(str)
  @overload(str, int)
  @overload(str, NoneType)
  def load(self, path: str, params: Optional[int] = None) -> QImage:
    """
    Calls Qt's 'QImage QSharedImageLoader::load(const QString &path,
    ImageParameters *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#load

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    params : Optional[int]
      The address of a 'QSharedImageLoader::ImageParameters', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address. May be left out, as in Qt: it is then None.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSharedImageLoader::load(const QString &path, ImageParameters
    #      *params)
    address = self.uglySide.call(
        'ritual_ZN18QSharedImageLoader4loadERK7QStringP5QListI8QVariantE',
        path, params,
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(str, int)
  @overload(str, NoneType)
  def loadFile(self, path: str, params: Optional[int]) -> QImage:
    """
    Calls Qt's 'QImage QSharedImageLoader::loadFile(const QString &path,
    ImageParameters *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#loadFile

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    params : Optional[int]
      The address of a 'QSharedImageLoader::ImageParameters', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSharedImageLoader::loadFile(const QString &path,
    #      ImageParameters *params)
    ritual = (
        'ritual_ZN18QSharedImageLoader8loadFileERK7QStringP5QListI8QVariant'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QSharedImageLoader8loadFileERK7QStringP5QListI8QV'
          'ariantE')
    address = self.uglySide.call(ritual, path, params)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(str, int)
  @overload(str, NoneType)
  def key(self, path: str, params: Optional[int]) -> str:
    """
    Calls Qt's 'QString QSharedImageLoader::key(const QString &path,
    ImageParameters *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedimageloader.html#key

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    params : Optional[int]
      The address of a 'QSharedImageLoader::ImageParameters', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSharedImageLoader::key(const QString &path, ImageParameters
    #      *params)
    ritual = 'ritual_ZN18QSharedImageLoader3keyERK7QStringP5QListI8QVariantE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QSharedImageLoader3keyERK7QStringP5QListI8QVarian'
          'tE')
    return self.uglySide.call(ritual, path, params)
