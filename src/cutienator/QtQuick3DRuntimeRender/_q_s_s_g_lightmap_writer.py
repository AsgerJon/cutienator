"""
QSSGLightmapWriter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapio_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapWriter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from . import QSSGLightmapIODataTag

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLightmapWriter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapWriter: a plain Python object standing in
  front of one C++ QSSGLightmapWriter.

  What exists
  -----------

  Every function of Qt's QSSGLightmapWriter that has a ritual and that Python
  can call so far, 6 names in all: 'open', 'writeF32Image', 'writeU32Image',
  'writeData', 'writeMap', 'close'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGLightmapWriter that Python can
  read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLightmapWriter::~QSSGLightmapWriter()': the destructor: Python
    never removes a C++ QSSGLightmapWriter.
  - Qt's 'writes the data member struct QSSGLightmapIOPrivate *
    QSSGLightmapWriter::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGLightmapWriter is created at the first use, not by
    'QSSGLightmapWriter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGLightmapWriter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  def open(stream: Optional[QIODevice]) -> Optional[QSSGLightmapWriter]:
    """
    Calls Qt's 'QSharedPointer<QSSGLightmapWriter>
    QSSGLightmapWriter::open(const QSharedPointer<QIODevice> &stream)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapwriter.html#open

    Parameters
    ----------

    stream : Optional[QIODevice]
      Passed on as a QSharedPointer<QIODevice> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    Returns
    -------

    Optional[QSSGLightmapWriter]
      The cute object the QSharedPointer<QSSGLightmapWriter> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSSGLightmapWriter> QSSGLightmapWriter::open(const
    #      QSharedPointer<QIODevice> &stream)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGLightmapWriter4openERK14QSharedPointerI9QIODeviceE',
        CuteMixin._sharedOf(stream, 'QtQuick3DRuntimeRender',
        'QSSGLightmapWriter__qsp_QIODevice'),
    )
    return QSSGLightmapWriter._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLightmapWriter__qsp_QSSGLightmapWriter')

  @staticmethod
  @overload(str)
  def open(path: str) -> Optional[QSSGLightmapWriter]:
    """
    Calls Qt's 'QSharedPointer<QSSGLightmapWriter>
    QSSGLightmapWriter::open(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapwriter.html#open

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGLightmapWriter]
      The cute object the QSharedPointer<QSSGLightmapWriter> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSSGLightmapWriter> QSSGLightmapWriter::open(const
    #      QString &path)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGLightmapWriter4openERK7QString',
        path,
    )
    return QSSGLightmapWriter._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLightmapWriter__qsp_QSSGLightmapWriter')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapWriter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLightmapWriter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QSSGLightmapIOPrivate *
    QSSGLightmapWriter::d'.
    """
    #  reads the data member struct QSSGLightmapIOPrivate *
    #      QSSGLightmapWriter::d
    return self.uglySide.call('ritual_get_18QSSGLightmapWriter1d')

  def close(self) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapWriter::close() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapwriter.html#close
    """
    #  bool QSSGLightmapWriter::close() const
    return self.uglySide.call('ritual_ZNK18QSSGLightmapWriter5closeEv')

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
    'QSSGLightmapWriter::QSSGLightmapWriter()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapwriter.html#QSSGLightmapWriter
    """
    #  QSSGLightmapWriter::QSSGLightmapWriter()
    self._noteCreation(QSSGLightmapWriter, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGLightmapWriterC1Ev',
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

  @overload(str, QSSGLightmapIODataTag, QByteArray)
  def writeF32Image(
      self,
      key: str,
      tag: QSSGLightmapIODataTag,
      imageFP32: QByteArray,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapWriter::writeF32Image(const QString &key,
    QSSGLightmapIODataTag tag, const QByteArray &imageFP32)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapwriter.html#writeF32Image

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    imageFP32 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QSSGLightmapWriter::writeF32Image(const QString &key,
    #      QSSGLightmapIODataTag tag, const QByteArray &imageFP32)
    return self.uglySide.call(
        'ritual_ZN18QSSGLightmapWriter13writeF32ImageERK7QString21QSSGLight'
        'mapIODataTagRK10QByteArray',
        key, tag.value, self._valueOf(imageFP32),
    )

  @overload(str, QSSGLightmapIODataTag, QByteArray)
  def writeU32Image(
      self,
      key: str,
      tag: QSSGLightmapIODataTag,
      imageU32: QByteArray,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapWriter::writeU32Image(const QString &key,
    QSSGLightmapIODataTag tag, const QByteArray &imageU32)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapwriter.html#writeU32Image

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    imageU32 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QSSGLightmapWriter::writeU32Image(const QString &key,
    #      QSSGLightmapIODataTag tag, const QByteArray &imageU32)
    return self.uglySide.call(
        'ritual_ZN18QSSGLightmapWriter13writeU32ImageERK7QString21QSSGLight'
        'mapIODataTagRK10QByteArray',
        key, tag.value, self._valueOf(imageU32),
    )

  @overload(str, QSSGLightmapIODataTag, QByteArray)
  def writeData(
      self,
      key: str,
      tag: QSSGLightmapIODataTag,
      buffer: QByteArray,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapWriter::writeData(const QString &key,
    QSSGLightmapIODataTag tag, const QByteArray &buffer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapwriter.html#writeData

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    buffer : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QSSGLightmapWriter::writeData(const QString &key,
    #      QSSGLightmapIODataTag tag, const QByteArray &buffer)
    return self.uglySide.call(
        'ritual_ZN18QSSGLightmapWriter9writeDataERK7QString21QSSGLightmapIO'
        'DataTagRK10QByteArray',
        key, tag.value, self._valueOf(buffer),
    )

  @overload(str, QSSGLightmapIODataTag, QMap[str, QVariant])
  def writeMap(
      self,
      key: str,
      tag: QSSGLightmapIODataTag,
      data: QMap[str, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapWriter::writeMap(const QString &key,
    QSSGLightmapIODataTag tag, const QVariantMap &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapwriter.html#writeMap

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QSSGLightmapWriter::writeMap(const QString &key,
    #      QSSGLightmapIODataTag tag, const QVariantMap &data)
    return self.uglySide.call(
        'ritual_ZN18QSSGLightmapWriter8writeMapERK7QString21QSSGLightmapIOD'
        'ataTagRK4QMapIS0_8QVariantE',
        key, tag.value, self._valueOf(data),
    )
