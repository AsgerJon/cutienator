"""
QuickSharedImageLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsSharedImage/6.12.0/QtLabsSharedImage/private/qsharedimageprovider_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QuickSharedImageLoader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from . import QSharedImageLoader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QImage

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QuickSharedImageLoader(QSharedImageLoader):
  """
  The cute side of Qt's QuickSharedImageLoader: a plain Python object
  standing in front of one C++ QuickSharedImageLoader.

  It is built on the cute 'QSharedImageLoader', as Qt's
  QuickSharedImageLoader is built on Qt's QSharedImageLoader, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QuickSharedImageLoader that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'loadFile', 'key'.
  None can be made from Python: one comes out of a function of another class
  that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QuickSharedImageLoader::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QuickSharedImageLoader::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QuickSharedImageLoader.

  What to expect
  --------------

  - The C++ QuickSharedImageLoader is created at the first use, not by
    'QuickSharedImageLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QuickSharedImageLoader.
  - Qt tells when it has removed the C++ QuickSharedImageLoader. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QuickSharedImageLoader that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QuickSharedImageLoader, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ImageParameter(CuteNum):
    """
    The enum 'QuickSharedImageLoader::ImageParameter' of Qt, with the 4 names
    Qt gives in it.
    """

    OriginalSize = Kee[int](0)
    RequestedSize = Kee[int](1)
    ProviderOptions = Kee[int](2)
    NumImageParameters = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QuickSharedImageLoader'

  #  A C++ QuickSharedImageLoader Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QuickSharedImageLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QuickSharedImageLoader::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/quicksharedimageloader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QuickSharedImageLoader::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QuickSharedImageLoader10metaObjectEv',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QuickSharedImageLoader::QuickSharedImageLoader(QObject *parent)':
    leans on 'QuickSharedImageLoader::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QuickSharedImageLoader.__init__' has no cute function yet. Qt's "
        "'QuickSharedImageLoader::QuickSharedImageLoader(QObject *parent)': "
        "leans on 'QuickSharedImageLoader::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(str, int)
  @overload(str, NoneType)
  def loadFile(self, path: str, params: Optional[int]) -> QImage:
    """
    Calls Qt's 'QImage QuickSharedImageLoader::loadFile(const QString &path,
    ImageParameters *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/quicksharedimageloader.html#loadFile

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
    #  QImage QuickSharedImageLoader::loadFile(const QString &path,
    #      ImageParameters *params)
    address = self.uglySide.call(
        'ritual_ZN22QuickSharedImageLoader8loadFileERK7QStringP5QListI8QVar'
        'iantE',
        path, params,
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(str, int)
  @overload(str, NoneType)
  def key(self, path: str, params: Optional[int]) -> str:
    """
    Calls Qt's 'QString QuickSharedImageLoader::key(const QString &path,
    ImageParameters *params)'.

    Qt's own words: https://doc.qt.io/qt-6/quicksharedimageloader.html#key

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
    #  QString QuickSharedImageLoader::key(const QString &path,
    #      ImageParameters *params)
    return self.uglySide.call(
        'ritual_ZN22QuickSharedImageLoader3keyERK7QStringP5QListI8QVariantE',
        path, params,
    )
