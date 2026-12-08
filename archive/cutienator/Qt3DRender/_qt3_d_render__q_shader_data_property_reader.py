"""
Qt3DRender::QShaderDataPropertyReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshaderdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QShaderDataPropertyReader to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QShaderDataPropertyReader(Qt3DRender.PropertyReaderInterface):
  """
  The cute side of Qt's Qt3DRender::QShaderDataPropertyReader: a plain Python
  object standing in front of one C++ Qt3DRender::QShaderDataPropertyReader.

  It is built on the cute 'Qt3DRender::PropertyReaderInterface', as Qt's
  Qt3DRender::QShaderDataPropertyReader is built on Qt's
  Qt3DRender::PropertyReaderInterface, and has everything that class has.

  C++ hands a Qt3DRender::QShaderDataPropertyReader around as a copy, so
  every C++ Qt3DRender::QShaderDataPropertyReader behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderDataPropertyReader that has a
  ritual and that Python can call so far, 1 name in all: 'readProperty'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QShaderDataPropertyReader::~QShaderDataPropertyReader()':
    the destructor: Python removes its C++
    Qt3DRender::QShaderDataPropertyReader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderDataPropertyReader is created at the first
    use, not by 'Qt3DRender::QShaderDataPropertyReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QShaderDataPropertyReader back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::QShaderDataPropertyReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderDataPropertyReader'

  #  Qt's '~Qt3DRender::QShaderDataPropertyReader()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QShaderDataPropertyReader
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender25QShaderDataPropertyReaderD1Ev'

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

  def __copy__(self) -> QShaderDataPropertyReader:
    """
    Gives a new Qt3DRender::QShaderDataPropertyReader made by Qt's copy
    constructor: a C++ Qt3DRender::QShaderDataPropertyReader of its own,
    which Python owns, holding what this one holds.
    """
    return QShaderDataPropertyReader(self)

  def __deepcopy__(self, memo: dict) -> QShaderDataPropertyReader:
    """As '__copy__': C++ copies a Qt3DRender::QShaderDataPropertyReader whole."""
    return QShaderDataPropertyReader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdatapropertyreader.html
    """
    #  Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader()
    self._noteCreation(QShaderDataPropertyReader, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender25QShaderDataPropertyReaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderDataPropertyReader) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader(const
    Qt3DRender::QShaderDataPropertyReader &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdatapropertyreader.html

    Parameters
    ----------

    other : QShaderDataPropertyReader
      Passed on as a value: Qt reads the C++
      Qt3DRender::QShaderDataPropertyReader, which stays Python's own.
    """
    #  Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader(const
    #      Qt3DRender::QShaderDataPropertyReader &other)
    self._noteCreation(QShaderDataPropertyReader, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QShaderDataPropertyReaderC1ERKS0_',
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

  @overload(QVariant)
  def readProperty(self, v: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DRender::QShaderDataPropertyReader::readProperty(const QVariant &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdatapropertyreader.html

    Parameters
    ----------

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DRender::QShaderDataPropertyReader::readProperty(const
    #      QVariant &v)
    ritual = (
        'ritual_ZN10Qt3DRender25QShaderDataPropertyReader12readPropertyERK8'
        'QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender25QShaderDataPropertyReader12readProper'
          'tyERK8QVariant')
    address = self.uglySide.call(ritual, self._valueOf(v))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)
