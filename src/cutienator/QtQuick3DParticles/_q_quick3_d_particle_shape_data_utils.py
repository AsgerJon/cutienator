"""
QQuick3DParticleShapeDataUtils binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticleshapedatautils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleShapeDataUtils to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMetaType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QCborStreamReader, QCborStreamWriter, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCborStreamReader = WAIT['QCborStreamReader']
  QCborStreamWriter = WAIT['QCborStreamWriter']
  QVariant = WAIT['QVariant']


class QQuick3DParticleShapeDataUtils(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DParticleShapeDataUtils: a plain Python object
  standing in front of one C++ QQuick3DParticleShapeDataUtils.

  C++ hands a QQuick3DParticleShapeDataUtils around as a copy, so every C++
  QQuick3DParticleShapeDataUtils behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleShapeDataUtils that has a ritual and
  that Python can call so far, 6 names in all: 'readValue', 'readString',
  'readReal', 'readShapeHeader', 'writeShapeHeader', 'writeValue'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DParticleShapeDataUtils::~QQuick3DParticleShapeDataUtils()':
    the destructor: Python removes its C++ QQuick3DParticleShapeDataUtils by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DParticleShapeDataUtils is created at the first use, not
    by 'QQuick3DParticleShapeDataUtils(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DParticleShapeDataUtils back gives a copy the
    ritual made for Python, in a new cute QQuick3DParticleShapeDataUtils.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCborStreamReader, QMetaType.Type)
  def readValue(reader: QCborStreamReader, type: QMetaType.Type) -> QVariant:
    """
    Calls Qt's 'QVariant
    QQuick3DParticleShapeDataUtils::readValue(QCborStreamReader &reader,
    QMetaType::Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html#readValue

    Parameters
    ----------

    reader : QCborStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : QMetaType.Type
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuick3DParticleShapeDataUtils::readValue(QCborStreamReader
    #      &reader, QMetaType::Type type)
    address = Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils9readValueER17QCborStream'
        'ReaderN9QMetaType4TypeE',
        CuteMixin._addressOf(reader), type.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(QCborStreamReader)
  def readString(reader: QCborStreamReader) -> str:
    """
    Calls Qt's 'QString
    QQuick3DParticleShapeDataUtils::readString(QCborStreamReader &reader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html#readString

    Parameters
    ----------

    reader : QCborStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DParticleShapeDataUtils::readString(QCborStreamReader
    #      &reader)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils10readStringER17QCborStre'
        'amReader',
        CuteMixin._addressOf(reader),
    )

  @staticmethod
  @overload(QCborStreamReader)
  def readReal(reader: QCborStreamReader) -> float:
    """
    Calls Qt's 'double
    QQuick3DParticleShapeDataUtils::readReal(QCborStreamReader &reader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html#readReal

    Parameters
    ----------

    reader : QCborStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  double QQuick3DParticleShapeDataUtils::readReal(QCborStreamReader
    #      &reader)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils8readRealER17QCborStreamR'
        'eader',
        CuteMixin._addressOf(reader),
    )

  @staticmethod
  @overload(QCborStreamReader)
  def readShapeHeader(reader: QCborStreamReader) -> int:
    """
    Calls Qt's 'int
    QQuick3DParticleShapeDataUtils::readShapeHeader(QCborStreamReader
    &reader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html

    Parameters
    ----------

    reader : QCborStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int QQuick3DParticleShapeDataUtils::readShapeHeader(QCborStreamReader
    #      &reader)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils15readShapeHeaderER17QCbo'
        'rStreamReader',
        CuteMixin._addressOf(reader),
    )

  @staticmethod
  @overload(QCborStreamWriter)
  @overload(QCborStreamWriter, int)
  def writeShapeHeader(writer: QCborStreamWriter, version: int = 1) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleShapeDataUtils::writeShapeHeader(QCborStreamWriter
    &writer, int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html

    Parameters
    ----------

    writer : QCborStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void
    #      QQuick3DParticleShapeDataUtils::writeShapeHeader(QCborStreamWriter
    #      &writer, int version)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils16writeShapeHeaderER17QCb'
        'orStreamWriteri',
        CuteMixin._addressOf(writer), version,
    )

  @staticmethod
  @overload(QCborStreamWriter, QVariant)
  def writeValue(writer: QCborStreamWriter, value: QVariant) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleShapeDataUtils::writeValue(QCborStreamWriter &writer,
    const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html#writeValue

    Parameters
    ----------

    writer : QCborStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQuick3DParticleShapeDataUtils::writeValue(QCborStreamWriter
    #      &writer, const QVariant &value)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleShapeDataUtils10writeValueER17QCborStre'
        'amWriterRK8QVariant',
        CuteMixin._addressOf(writer), CuteMixin._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleShapeDataUtils'

  #  Qt's '~QQuick3DParticleShapeDataUtils()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DParticleShapeDataUtils behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQuick3DParticleShapeDataUtilsD1Ev'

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

  def __copy__(self) -> QQuick3DParticleShapeDataUtils:
    """
    Gives a new QQuick3DParticleShapeDataUtils made by Qt's copy constructor:
    a C++ QQuick3DParticleShapeDataUtils of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DParticleShapeDataUtils(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DParticleShapeDataUtils:
    """As '__copy__': C++ copies a QQuick3DParticleShapeDataUtils whole."""
    return QQuick3DParticleShapeDataUtils(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleShapeDataUtils::QQuick3DParticleShapeDataUtils()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html
    """
    #  QQuick3DParticleShapeDataUtils::QQuick3DParticleShapeDataUtils()
    self._noteCreation(
        QQuick3DParticleShapeDataUtils, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN30QQuick3DParticleShapeDataUtilsC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DParticleShapeDataUtils) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleShapeDataUtils::QQuick3DParticleShapeDataUtils(const
    QQuick3DParticleShapeDataUtils &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleshapedatautils.html

    Parameters
    ----------

    other : QQuick3DParticleShapeDataUtils
      Passed on as a value: Qt reads the C++ QQuick3DParticleShapeDataUtils,
      which stays Python's own.
    """
    #  QQuick3DParticleShapeDataUtils::QQuick3DParticleShapeDataUtils(const
    #      QQuick3DParticleShapeDataUtils &other)
    self._noteCreation(
        QQuick3DParticleShapeDataUtils, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN30QQuick3DParticleShapeDataUtilsC1ERKS_',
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
