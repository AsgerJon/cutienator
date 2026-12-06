"""
QSSGInputUtil binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGInputUtil to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice, QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGInputUtil(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGInputUtil: a plain Python object standing in
  front of one C++ QSSGInputUtil.

  C++ hands a QSSGInputUtil around as a copy, so every C++ QSSGInputUtil
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGInputUtil that has a ritual and that Python can
  call so far, 2 names in all: 'getStreamForFile', 'getStreamForTextureFile'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGInputUtil::~QSSGInputUtil()': the destructor: Python removes
    its C++ QSSGInputUtil by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGInputUtil is created at the first use, not by
    'QSSGInputUtil(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGInputUtil back gives a copy the ritual made for
    Python, in a new cute QSSGInputUtil.
  """

  #  The enums Qt writes inside QSSGInputUtil, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FileType(CuteNum):
    """
    The enum 'QSSGInputUtil::FileType' of Qt, with the 4 names Qt gives in
    it.
    """

    UnknownFile = Kee[int](0)
    ImageFile = Kee[int](1)
    TextureFile = Kee[int](2)
    HdrFile = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(str, bool)
  @overload(str, bool, QString)
  @overload(str, bool, NoneType)
  def getStreamForFile(
      inPath: str,
      inQuiet: bool = False,
      outPath: Optional[QString] = None,
  ) -> Optional[QIODevice]:
    """
    Calls Qt's 'QSharedPointer<QIODevice>
    QSSGInputUtil::getStreamForFile(const QString &inPath, bool inQuiet,
    QString *outPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssginpututil.html#getStreamForFile

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    inQuiet : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    outPath : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QIODevice]
      The cute object the QSharedPointer<QIODevice> Qt gave back points at,
      which holds a copy of it, so the object lives as long as Python holds
      it; None when it points at none.
    """
    #  QSharedPointer<QIODevice> QSSGInputUtil::getStreamForFile(const
    #      QString &inPath, bool inQuiet, QString *outPath)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGInputUtil16getStreamForFileERK7QStringbPS0_',
        inPath, inQuiet, CuteMixin._addressOf(outPath),
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGInputUtil__qsp_QIODevice')

  @staticmethod
  @overload(str)
  @overload(str, bool)
  @overload(str, bool, QString)
  @overload(str, bool, NoneType)
  @overload(str, bool, QString, int)
  @overload(str, bool, QString, NoneType)
  @overload(str, bool, NoneType, int)
  @overload(str, bool, NoneType, NoneType)
  def getStreamForTextureFile(
      inPath: str,
      inQuiet: bool = False,
      outPath: Optional[QString] = None,
      outFileType: Optional[int] = None,
  ) -> Optional[QIODevice]:
    """
    Calls Qt's 'QSharedPointer<QIODevice>
    QSSGInputUtil::getStreamForTextureFile(const QString &inPath, bool
    inQuiet, QString *outPath, FileType *outFileType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssginpututil.html#getStreamForTextureFile

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    inQuiet : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    outPath : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    outFileType : Optional[int]
      The address of a 'QSSGInputUtil::FileType', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QIODevice]
      The cute object the QSharedPointer<QIODevice> Qt gave back points at,
      which holds a copy of it, so the object lives as long as Python holds
      it; None when it points at none.
    """
    #  QSharedPointer<QIODevice> QSSGInputUtil::getStreamForTextureFile(const
    #      QString &inPath, bool inQuiet, QString *outPath, FileType
    #      *outFileType)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGInputUtil23getStreamForTextureFileERK7QStringbPS0_P'
        'NS_8FileTypeE',
        inPath, inQuiet, CuteMixin._addressOf(outPath), outFileType,
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGInputUtil__qsp_QIODevice')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGInputUtil'

  #  Qt's '~QSSGInputUtil()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGInputUtil behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGInputUtilD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGInputUtil:
    """
    Gives a new QSSGInputUtil made by Qt's copy constructor: a C++
    QSSGInputUtil of its own, which Python owns, holding what this one holds.
    """
    return QSSGInputUtil(self)

  def __deepcopy__(self, memo: dict) -> QSSGInputUtil:
    """As '__copy__': C++ copies a QSSGInputUtil whole."""
    return QSSGInputUtil(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGInputUtil::QSSGInputUtil()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssginpututil.html#QSSGInputUtil
    """
    #  QSSGInputUtil::QSSGInputUtil()
    self._noteCreation(QSSGInputUtil, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGInputUtilC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGInputUtil) -> None:
    """
    Notes what was given, for Qt's 'QSSGInputUtil::QSSGInputUtil(const
    QSSGInputUtil &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssginpututil.html#QSSGInputUtil

    Parameters
    ----------

    other : QSSGInputUtil
      Passed on as a value: Qt reads the C++ QSSGInputUtil, which stays
      Python's own.
    """
    #  QSSGInputUtil::QSSGInputUtil(const QSSGInputUtil &other)
    self._noteCreation(QSSGInputUtil, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGInputUtilC1ERKS_',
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
