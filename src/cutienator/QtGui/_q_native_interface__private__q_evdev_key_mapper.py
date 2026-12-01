"""
QNativeInterface::Private::QEvdevKeyMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qkeymapper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QNativeInterface::Private::QEvdevKeyMapper to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QEvdevKeyMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::Private::QEvdevKeyMapper: a plain
  Python object standing in front of one C++
  QNativeInterface::Private::QEvdevKeyMapper.

  What exists
  -----------

  Every function of Qt's QNativeInterface::Private::QEvdevKeyMapper that has
  a ritual and that Python can call so far, 2 names in all: 'loadKeymap',
  'switchLang'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::Private::QEvdevKeyMapper::~QEvdevKeyMapper()':
    the destructor: Python never removes a C++
    QNativeInterface::Private::QEvdevKeyMapper.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::Private::QEvdevKeyMapper is created at the
    first use, not by 'QNativeInterface::Private::QEvdevKeyMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::Private::QEvdevKeyMapper.
  """

  #  The classes Qt writes inside QNativeInterface::Private::QEvdevKeyMapper,
  #  each a class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QNativeInterface::Private::QEvdevKeyMapper::TypeInfo: a plain Python
    object standing in front of one C++
    QNativeInterface::Private::QEvdevKeyMapper::TypeInfo.

    C++ hands a QNativeInterface::Private::QEvdevKeyMapper::TypeInfo around
    as a copy, so every C++
    QNativeInterface::Private::QEvdevKeyMapper::TypeInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::Private::QEvdevKeyMapper::TypeInfo
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QNativeInterface::Private::QEvdevKeyMapper::TypeInfo::~TypeInfo()':
      the destructor: Python removes its C++
      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::Private::QEvdevKeyMapper::TypeInfo is created
      at the first use, not by
      'QNativeInterface::Private::QEvdevKeyMapper::TypeInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo back gives a copy
      the ritual made for Python, in a new cute
      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::Private::QEvdevKeyMapper::TypeInfo'

    #  Qt's '~QNativeInterface::Private::QEvdevKeyMapper::TypeInfo()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QNativeInterface::Private::QEvdevKeyMapper::TypeInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapper8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::Private::QEvdevKeyMapper::TypeInfo made
      by Qt's copy constructor: a C++
      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QEvdevKeyMapper.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::Private::QEvdevKeyMapper::TypeInfo whole."""
      return QEvdevKeyMapper.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QEvdevKeyMapper::TypeInfo::TypeInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qevdevkeymapper-typeinfo.html
      """
      #  QNativeInterface::Private::QEvdevKeyMapper::TypeInfo::TypeInfo()
      self._noteCreation(QEvdevKeyMapper.TypeInfo, lambda: Rituals.call(
          'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapper8TypeInfoC1E'
          'v',
      ))

    @overload(THIS)
    def __init__(self, other: QEvdevKeyMapper.TypeInfo) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QEvdevKeyMapper::TypeInfo::TypeInfo(const
      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qevdevkeymapper-typeinfo.html

      Parameters
      ----------

      other : QEvdevKeyMapper.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::Private::QEvdevKeyMapper::TypeInfo, which stays
        Python's own.
      """
      #  QNativeInterface::Private::QEvdevKeyMapper::TypeInfo::TypeInfo(const
      #      QNativeInterface::Private::QEvdevKeyMapper::TypeInfo &other)
      self._noteCreation(QEvdevKeyMapper.TypeInfo, lambda: Rituals.call(
          'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapper8TypeInfoC1E'
          'RKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::Private::QEvdevKeyMapper'

  #  A C++ QNativeInterface::Private::QEvdevKeyMapper Python makes is of a
  #  C++ class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_Private_QEvdevKeyMapper'

  #  The functions Qt calls itself that
  #  QNativeInterface::Private::QEvdevKeyMapper is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'loadKeymap': (
          ('_ZN16QNativeInterface7Private15QEvdevKeyMapper10loadKeymapERK7Q'
           'String',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'switchLang': (
          ('_ZN16QNativeInterface7Private15QEvdevKeyMapper10switchLangEv',
           ('nothing', 'nothing', ''),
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
    'QNativeInterface::Private::QEvdevKeyMapper::QEvdevKeyMapper()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qevdevkeymapper.html
    """
    #  QNativeInterface::Private::QEvdevKeyMapper::QEvdevKeyMapper()
    self._noteCreation(QEvdevKeyMapper, lambda: Rituals.call(
        'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapperC1Ev',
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

  @overload(str)
  def loadKeymap(self, filename: str) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QEvdevKeyMapper::loadKeymap(const QString
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qevdevkeymapper.html

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeInterface::Private::QEvdevKeyMapper::loadKeymap(const
    #      QString &filename)
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapper10loadKeymapER'
        'K7QString',
        filename,
    )

  def switchLang(self) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QEvdevKeyMapper::switchLang()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qevdevkeymapper.html
    """
    #  void QNativeInterface::Private::QEvdevKeyMapper::switchLang()
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private15QEvdevKeyMapper10switchLangEv',
    )
