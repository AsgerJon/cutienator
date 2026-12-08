"""
QXdgDBusImageStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbustraytypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QXdgDBusImageStruct to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QXdgDBusImageStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXdgDBusImageStruct: a plain Python object standing
  in front of one C++ QXdgDBusImageStruct.

  C++ hands a QXdgDBusImageStruct around as a copy, so every C++
  QXdgDBusImageStruct behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QXdgDBusImageStruct yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QXdgDBusImageStruct that
  Python can read are attributes, 3 in all: 'width', 'height', 'data'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXdgDBusImageStruct::~QXdgDBusImageStruct()': the destructor:
    Python removes its C++ QXdgDBusImageStruct by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QXdgDBusImageStruct is created at the first use, not by
    'QXdgDBusImageStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXdgDBusImageStruct back gives a copy the ritual made
    for Python, in a new cute QXdgDBusImageStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXdgDBusImageStruct'

  #  Qt's '~QXdgDBusImageStruct()'. Naming it makes this a value class:
  #  Python owns every C++ QXdgDBusImageStruct behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QXdgDBusImageStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXdgDBusImageStruct, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  width = Field()
  height = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QXdgDBusImageStruct::width'.
    """
    #  reads the data member int QXdgDBusImageStruct::width
    return self.uglySide.call('ritual_get_19QXdgDBusImageStruct5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QXdgDBusImageStruct::height'.
    """
    #  reads the data member int QXdgDBusImageStruct::height
    return self.uglySide.call('ritual_get_19QXdgDBusImageStruct6height')

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QXdgDBusImageStruct::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QXdgDBusImageStruct. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QXdgDBusImageStruct::data
    address = self.uglySide.call('ritual_get_19QXdgDBusImageStruct4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXdgDBusImageStruct::width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QXdgDBusImageStruct::width
    self.uglySide.call('ritual_set_19QXdgDBusImageStruct5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXdgDBusImageStruct::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QXdgDBusImageStruct::height
    self.uglySide.call('ritual_set_19QXdgDBusImageStruct6height', value)

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QXdgDBusImageStruct::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QXdgDBusImageStruct::data
    self.uglySide.call(
        'ritual_set_19QXdgDBusImageStruct4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXdgDBusImageStruct:
    """
    Gives a new QXdgDBusImageStruct made by Qt's copy constructor: a C++
    QXdgDBusImageStruct of its own, which Python owns, holding what this one
    holds.
    """
    return QXdgDBusImageStruct(self)

  def __deepcopy__(self, memo: dict) -> QXdgDBusImageStruct:
    """As '__copy__': C++ copies a QXdgDBusImageStruct whole."""
    return QXdgDBusImageStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXdgDBusImageStruct::QXdgDBusImageStruct()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxdgdbusimagestruct.html#QXdgDBusImageStruct
    """
    #  QXdgDBusImageStruct::QXdgDBusImageStruct()
    self._noteCreation(QXdgDBusImageStruct, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QXdgDBusImageStructC1Ev',
    ))

  @overload(int, int)
  def __init__(self, w: int, h: int) -> None:
    """
    Notes what was given, for Qt's
    'QXdgDBusImageStruct::QXdgDBusImageStruct(int w, int h)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxdgdbusimagestruct.html#QXdgDBusImageStruct

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.
    """
    #  QXdgDBusImageStruct::QXdgDBusImageStruct(int w, int h)
    self._noteCreation(QXdgDBusImageStruct, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QXdgDBusImageStructC1Eii', w, h,
    ))

  @overload(THIS)
  def __init__(self, other: QXdgDBusImageStruct) -> None:
    """
    Notes what was given, for Qt's
    'QXdgDBusImageStruct::QXdgDBusImageStruct(const QXdgDBusImageStruct
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxdgdbusimagestruct.html#QXdgDBusImageStruct

    Parameters
    ----------

    other : QXdgDBusImageStruct
      Passed on as a value: Qt reads the C++ QXdgDBusImageStruct, which stays
      Python's own.
    """
    #  QXdgDBusImageStruct::QXdgDBusImageStruct(const QXdgDBusImageStruct
    #      &other)
    self._noteCreation(QXdgDBusImageStruct, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QXdgDBusImageStructC1ERKS_',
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


#  Qt's 'QList<QXdgDBusImageStruct>': the list of QXdgDBusImageStruct, which
#  'QList[QXdgDBusImageStruct]' gives. It is made here, so that there is one
#  as soon as there can be a QXdgDBusImageStruct. Qt has a name of its own
#  for it.
QXdgDBusImageVector = QList.createSpecialization(
    QXdgDBusImageStruct, 'value',
    name='QXdgDBusImageVector',
    make='ritual_list_make_QXdgDBusImageStruct',
    add='ritual_list_add_QXdgDBusImageStruct',
    size='ritual_list_size_QXdgDBusImageStruct',
    at='ritual_list_at_QXdgDBusImageStruct',
    drop='ritual_list_drop_QXdgDBusImageStruct',
)
