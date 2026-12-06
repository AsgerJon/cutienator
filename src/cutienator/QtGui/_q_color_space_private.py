"""
QColorSpacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolorspace_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QColorSpacePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QColorSpace

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QColorTransform, QColorTrcLut
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QColorSpacePrivate(QSharedData):
  """
  The cute side of Qt's QColorSpacePrivate: a plain Python object standing in
  front of one C++ QColorSpacePrivate.

  It is built on the cute 'QSharedData', as Qt's QColorSpacePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QColorSpacePrivate around as a copy, so every C++
  QColorSpacePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColorSpacePrivate that has a ritual and that Python
  can call so far, 13 names in all: 'get', 'equals', 'isValid', 'initialize',
  'setToXyzMatrix', 'setTransferFunction', 'identifyColorSpace',
  'setTransferFunctionTable', 'setTransferFunctionTables',
  'transformationToColorSpace', 'transformationToXYZ',
  'isThreeComponentMatrix', 'clearElementListProcessingForEdit'. It can be
  made from Python, in 10 ways; see '__init__'. The data members of Qt's
  QColorSpacePrivate that Python can read are attributes, 13 in all:
  'namedColorSpace', 'primaries', 'transferFunction', 'transformModel',
  'colorModel', 'gamma', 'whitePoint', 'toXyz', 'chad', 'isPcsLab',
  'description', 'userDescription', 'iccProfile'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorSpacePrivate *QColorSpacePrivate::get(QColorSpace
    &colorSpace)': takes in Python what 'const QColorSpacePrivate
    *QColorSpacePrivate::get(const QColorSpace &colorSpace)' takes.
  - Qt's 'QColorSpacePrivate::~QColorSpacePrivate()': the destructor: Python
    removes its C++ QColorSpacePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QColorSpacePrivate is created at the first use, not by
    'QColorSpacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorSpacePrivate back gives a copy the ritual made
    for Python, in a new cute QColorSpacePrivate.
  """

  #  The classes Qt writes inside QColorSpacePrivate, each a class in here as
  #  in C++.

  class LUT(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QColorSpacePrivate::LUT: a plain Python object
    standing in front of one C++ QColorSpacePrivate::LUT.

    C++ hands a QColorSpacePrivate::LUT around as a copy, so every C++
    QColorSpacePrivate::LUT behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QColorSpacePrivate::LUT that has a ritual and that
    Python can call so far, 1 name in all: '__getitem__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QColorSpacePrivate::LUT that Python can read are attributes, 1 in all:
    'generated'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QColorSpacePrivate::LUT::~LUT()': the destructor: Python removes
      its C++ QColorSpacePrivate::LUT by it, and has no other use for it.
    - Qt's 'std::shared_ptr<QColorTrcLut>
      &QColorSpacePrivate::LUT::operator[](int i)': gives
      'std::shared_ptr<QColorTrcLut>', which has no cute class yet.

    What to expect
    --------------

    - The C++ QColorSpacePrivate::LUT is created at the first use, not by
      'QColorSpacePrivate::LUT(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QColorSpacePrivate::LUT back gives a copy the
      ritual made for Python, in a new cute QColorSpacePrivate::LUT.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QColorSpacePrivate::LUT'

    #  Qt's '~QColorSpacePrivate::LUT()'. Naming it makes this a value class:
    #  Python owns every C++ QColorSpacePrivate::LUT behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QColorSpacePrivate3LUTD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QColorSpacePrivate::LUT, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    generated = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generated.GET
    def _getGenerated(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt QColorSpacePrivate::LUT::generated'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QColorSpacePrivate::LUT. It keeps this object
      alive while it is held.
      """
      #  reads the data member QAtomicInt QColorSpacePrivate::LUT::generated
      address = self.uglySide.call(
          'ritual_get_18QColorSpacePrivate3LUT9generated',
      )
      from ..QtCore import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generated.SET
    def _setGenerated(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt
      QColorSpacePrivate::LUT::generated'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('generated', value, QAtomicInt)
      #  writes the data member QAtomicInt QColorSpacePrivate::LUT::generated
      self.uglySide.call(
          'ritual_set_18QColorSpacePrivate3LUT9generated',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LUT:
      """
      Gives a new QColorSpacePrivate::LUT made by Qt's copy constructor: a
      C++ QColorSpacePrivate::LUT of its own, which Python owns, holding what
      this one holds.
      """
      return QColorSpacePrivate.LUT(self)

    def __deepcopy__(self, memo: dict) -> LUT:
      """As '__copy__': C++ copies a QColorSpacePrivate::LUT whole."""
      return QColorSpacePrivate.LUT(self)

    @overload(int)
    def __getitem__(self, i: int) -> Optional[QColorTrcLut]:
      """
      Calls Qt's 'const std::shared_ptr<QColorTrcLut>
      &QColorSpacePrivate::LUT::operator[](int i) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspaceprivate-lut.html#operator[]

      Parameters
      ----------

      i : int
        Passed on as it is.

      Returns
      -------

      Optional[QColorTrcLut]
        The cute object the std::shared_ptr<QColorTrcLut> Qt gave back points
        at, which holds a copy of it, so the object lives as long as Python
        holds it; None when it points at none.
      """
      #  const std::shared_ptr<QColorTrcLut>
      #      &QColorSpacePrivate::LUT::operator[](int i) const
      address = self.uglySide.call(
          'ritual_ZNK18QColorSpacePrivate3LUTixEi', i,
      )
      from . import QColorTrcLut
      return QColorTrcLut._cuteShared(
          address,
          'QtGui',
          'QColorSpacePrivate_LUT__ssp_QColorTrcLut')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QColorSpacePrivate::LUT::LUT()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate-lut.html#LUT
      """
      #  QColorSpacePrivate::LUT::LUT()
      self._noteCreation(QColorSpacePrivate.LUT, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN18QColorSpacePrivate3LUTC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QColorSpacePrivate.LUT) -> None:
      """
      Notes what was given, for Qt's 'QColorSpacePrivate::LUT::LUT(const LUT
      &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate-lut.html#LUT

      Parameters
      ----------

      other : QColorSpacePrivate.LUT
        Passed on as a value: Qt reads the C++ QColorSpacePrivate::LUT, which
        stays Python's own.
      """
      #  QColorSpacePrivate::LUT::LUT(const LUT &other)
      self._noteCreation(QColorSpacePrivate.LUT, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN18QColorSpacePrivate3LUTC1ERKS0_',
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

  class TransferElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QColorSpacePrivate::TransferElement: a plain Python
    object standing in front of one C++ QColorSpacePrivate::TransferElement.

    C++ hands a QColorSpacePrivate::TransferElement around as a copy, so
    every C++ QColorSpacePrivate::TransferElement behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QColorSpacePrivate::TransferElement yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QColorSpacePrivate::TransferElement::~TransferElement()': the
      destructor: Python removes its C++ QColorSpacePrivate::TransferElement
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QColorSpacePrivate::TransferElement is created at the first
      use, not by 'QColorSpacePrivate::TransferElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QColorSpacePrivate::TransferElement back gives a
      copy the ritual made for Python, in a new cute
      QColorSpacePrivate::TransferElement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QColorSpacePrivate::TransferElement'

    #  Qt's '~QColorSpacePrivate::TransferElement()'. Naming it makes this a
    #  value class: Python owns every C++ QColorSpacePrivate::TransferElement
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QColorSpacePrivate15TransferElementD1Ev'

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

    def __copy__(self) -> TransferElement:
      """
      Gives a new QColorSpacePrivate::TransferElement made by Qt's copy
      constructor: a C++ QColorSpacePrivate::TransferElement of its own,
      which Python owns, holding what this one holds.
      """
      return QColorSpacePrivate.TransferElement(self)

    def __deepcopy__(self, memo: dict) -> TransferElement:
      """As '__copy__': C++ copies a QColorSpacePrivate::TransferElement whole."""
      return QColorSpacePrivate.TransferElement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QColorSpacePrivate::TransferElement::TransferElement()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspaceprivate-transferelement.html
      """
      #  QColorSpacePrivate::TransferElement::TransferElement()
      self._noteCreation(
          QColorSpacePrivate.TransferElement, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QColorSpacePrivate15TransferElementC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QColorSpacePrivate.TransferElement) -> None:
      """
      Notes what was given, for Qt's
      'QColorSpacePrivate::TransferElement::TransferElement(const
      QColorSpacePrivate::TransferElement &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspaceprivate-transferelement.html

      Parameters
      ----------

      other : QColorSpacePrivate.TransferElement
        Passed on as a value: Qt reads the C++
        QColorSpacePrivate::TransferElement, which stays Python's own.
      """
      #  QColorSpacePrivate::TransferElement::TransferElement(const
      #      QColorSpacePrivate::TransferElement &other)
      self._noteCreation(
          QColorSpacePrivate.TransferElement, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QColorSpacePrivate15TransferElementC1ERKS0_',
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

  @staticmethod
  @overload(QColorSpace)
  def get(colorSpace: QColorSpace) -> Optional[QColorSpacePrivate]:
    """
    Calls Qt's 'const QColorSpacePrivate *QColorSpacePrivate::get(const
    QColorSpace &colorSpace)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate.html#get

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    Returns
    -------

    Optional[QColorSpacePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QColorSpacePrivate *QColorSpacePrivate::get(const QColorSpace
    #      &colorSpace)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QColorSpacePrivate3getERK11QColorSpace',
        CuteMixin._valueOf(colorSpace),
    )
    return QColorSpacePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorSpacePrivate'

  #  What C++ makes a QColorSpacePrivate of, unasked, where a
  #  QColorSpacePrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QColorSpacePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QColorSpace.NamedColorSpace',)

  #  Qt's '~QColorSpacePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QColorSpacePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QColorSpacePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorSpacePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  namedColorSpace = Field()
  primaries = Field()
  transferFunction = Field()
  transformModel = Field()
  colorModel = Field()
  gamma = Field()
  whitePoint = Field()
  toXyz = Field()
  chad = Field()
  isPcsLab = Field()
  description = Field()
  userDescription = Field()
  iccProfile = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @namedColorSpace.GET
  def _getNamedColorSpace(self) -> QColorSpace.NamedColorSpace:
    """
    Reads Qt's data member 'QColorSpace::NamedColorSpace
    QColorSpacePrivate::namedColorSpace'.
    """
    #  reads the data member QColorSpace::NamedColorSpace
    #      QColorSpacePrivate::namedColorSpace
    return QColorSpace.NamedColorSpace(self.uglySide.call(
        'ritual_get_18QColorSpacePrivate15namedColorSpace',
    ))

  @primaries.GET
  def _getPrimaries(self) -> QColorSpace.Primaries:
    """
    Reads Qt's data member 'QColorSpace::Primaries
    QColorSpacePrivate::primaries'.
    """
    #  reads the data member QColorSpace::Primaries
    #      QColorSpacePrivate::primaries
    return QColorSpace.Primaries(self.uglySide.call(
        'ritual_get_18QColorSpacePrivate9primaries',
    ))

  @transferFunction.GET
  def _getTransferFunction(self) -> QColorSpace.TransferFunction:
    """
    Reads Qt's data member 'QColorSpace::TransferFunction
    QColorSpacePrivate::transferFunction'.
    """
    #  reads the data member QColorSpace::TransferFunction
    #      QColorSpacePrivate::transferFunction
    return QColorSpace.TransferFunction(self.uglySide.call(
        'ritual_get_18QColorSpacePrivate16transferFunction',
    ))

  @transformModel.GET
  def _getTransformModel(self) -> QColorSpace.TransformModel:
    """
    Reads Qt's data member 'QColorSpace::TransformModel
    QColorSpacePrivate::transformModel'.
    """
    #  reads the data member QColorSpace::TransformModel
    #      QColorSpacePrivate::transformModel
    return QColorSpace.TransformModel(self.uglySide.call(
        'ritual_get_18QColorSpacePrivate14transformModel',
    ))

  @colorModel.GET
  def _getColorModel(self) -> QColorSpace.ColorModel:
    """
    Reads Qt's data member 'QColorSpace::ColorModel
    QColorSpacePrivate::colorModel'.
    """
    #  reads the data member QColorSpace::ColorModel
    #      QColorSpacePrivate::colorModel
    return QColorSpace.ColorModel(self.uglySide.call(
        'ritual_get_18QColorSpacePrivate10colorModel',
    ))

  @gamma.GET
  def _getGamma(self) -> float:
    """
    Reads Qt's data member 'float QColorSpacePrivate::gamma'.
    """
    #  reads the data member float QColorSpacePrivate::gamma
    return self.uglySide.call('ritual_get_18QColorSpacePrivate5gamma')

  @whitePoint.GET
  def _getWhitePoint(self) -> QColorVector:
    """
    Reads Qt's data member 'QColorVector QColorSpacePrivate::whitePoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QColorSpacePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColorVector QColorSpacePrivate::whitePoint
    address = self.uglySide.call(
        'ritual_get_18QColorSpacePrivate10whitePoint',
    )
    from . import QColorVector
    return QColorVector._cuteInside(address, self)

  @toXyz.GET
  def _getToXyz(self) -> QColorMatrix:
    """
    Reads Qt's data member 'QColorMatrix QColorSpacePrivate::toXyz' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QColorSpacePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColorMatrix QColorSpacePrivate::toXyz
    address = self.uglySide.call('ritual_get_18QColorSpacePrivate5toXyz')
    from . import QColorMatrix
    return QColorMatrix._cuteInside(address, self)

  @chad.GET
  def _getChad(self) -> QColorMatrix:
    """
    Reads Qt's data member 'QColorMatrix QColorSpacePrivate::chad' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QColorSpacePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColorMatrix QColorSpacePrivate::chad
    address = self.uglySide.call('ritual_get_18QColorSpacePrivate4chad')
    from . import QColorMatrix
    return QColorMatrix._cuteInside(address, self)

  @isPcsLab.GET
  def _getIsPcsLab(self) -> bool:
    """
    Reads Qt's data member 'bool QColorSpacePrivate::isPcsLab'.
    """
    #  reads the data member bool QColorSpacePrivate::isPcsLab
    return self.uglySide.call('ritual_get_18QColorSpacePrivate8isPcsLab')

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QColorSpacePrivate::description'.
    """
    #  reads the data member QString QColorSpacePrivate::description
    return self.uglySide.call('ritual_get_18QColorSpacePrivate11description')

  @userDescription.GET
  def _getUserDescription(self) -> str:
    """
    Reads Qt's data member 'QString QColorSpacePrivate::userDescription'.
    """
    #  reads the data member QString QColorSpacePrivate::userDescription
    return self.uglySide.call(
        'ritual_get_18QColorSpacePrivate15userDescription',
    )

  @iccProfile.GET
  def _getIccProfile(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QColorSpacePrivate::iccProfile' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QColorSpacePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QColorSpacePrivate::iccProfile
    address = self.uglySide.call(
        'ritual_get_18QColorSpacePrivate10iccProfile',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @overload(THIS)
  @overload(NoneType)
  def equals(self, other: Optional[QColorSpacePrivate]) -> bool:
    """
    Calls Qt's 'bool QColorSpacePrivate::equals(const QColorSpacePrivate
    *other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate.html#equals

    Parameters
    ----------

    other : Optional[QColorSpacePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QColorSpacePrivate::equals(const QColorSpacePrivate *other) const
    return self.uglySide.call(
        'ritual_ZNK18QColorSpacePrivate6equalsEPKS_', self._addressOf(other),
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QColorSpacePrivate::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate.html#isValid
    """
    #  bool QColorSpacePrivate::isValid() const
    return self.uglySide.call('ritual_ZNK18QColorSpacePrivate7isValidEv')

  @overload(THIS)
  @overload(NoneType)
  def transformationToColorSpace(
      self,
      out: Optional[QColorSpacePrivate],
  ) -> QColorTransform:
    """
    Calls Qt's 'QColorTransform
    QColorSpacePrivate::transformationToColorSpace(const QColorSpacePrivate
    *out) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#transformationToColorSpace

    Parameters
    ----------

    out : Optional[QColorSpacePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QColorTransform
      A new cute QColorTransform around the copy Qt gave back. Python owns
      it.
    """
    #  QColorTransform QColorSpacePrivate::transformationToColorSpace(const
    #      QColorSpacePrivate *out) const
    address = self.uglySide.call(
        'ritual_ZNK18QColorSpacePrivate26transformationToColorSpaceEPKS_',
        self._addressOf(out),
    )
    from . import QColorTransform
    return QColorTransform._cuteOwning(address)

  def transformationToXYZ(self) -> QColorTransform:
    """
    Calls Qt's 'QColorTransform QColorSpacePrivate::transformationToXYZ()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#transformationToXYZ

    Returns
    -------

    QColorTransform
      A new cute QColorTransform around the copy Qt gave back. Python owns
      it.
    """
    #  QColorTransform QColorSpacePrivate::transformationToXYZ() const
    address = self.uglySide.call(
        'ritual_ZNK18QColorSpacePrivate19transformationToXYZEv',
    )
    from . import QColorTransform
    return QColorTransform._cuteOwning(address)

  def isThreeComponentMatrix(self) -> bool:
    """
    Calls Qt's 'bool QColorSpacePrivate::isThreeComponentMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#isThreeComponentMatrix
    """
    #  bool QColorSpacePrivate::isThreeComponentMatrix() const
    return self.uglySide.call(
        'ritual_ZNK18QColorSpacePrivate22isThreeComponentMatrixEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @namedColorSpace.SET
  def _setNamedColorSpace(self, value: QColorSpace.NamedColorSpace) -> None:
    """
    Writes Qt's data member 'QColorSpace::NamedColorSpace
    QColorSpacePrivate::namedColorSpace'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QColorSpace.NamedColorSpace):
      raise TypeException(
          'namedColorSpace', value, QColorSpace.NamedColorSpace)
    #  writes the data member QColorSpace::NamedColorSpace
    #      QColorSpacePrivate::namedColorSpace
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate15namedColorSpace', value.value,
    )

  @primaries.SET
  def _setPrimaries(self, value: QColorSpace.Primaries) -> None:
    """
    Writes Qt's data member 'QColorSpace::Primaries
    QColorSpacePrivate::primaries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QColorSpace.Primaries):
      raise TypeException('primaries', value, QColorSpace.Primaries)
    #  writes the data member QColorSpace::Primaries
    #      QColorSpacePrivate::primaries
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate9primaries', value.value,
    )

  @transferFunction.SET
  def _setTransferFunction(
      self,
      value: QColorSpace.TransferFunction,
  ) -> None:
    """
    Writes Qt's data member 'QColorSpace::TransferFunction
    QColorSpacePrivate::transferFunction'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QColorSpace.TransferFunction):
      raise TypeException(
          'transferFunction', value, QColorSpace.TransferFunction)
    #  writes the data member QColorSpace::TransferFunction
    #      QColorSpacePrivate::transferFunction
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate16transferFunction', value.value,
    )

  @transformModel.SET
  def _setTransformModel(self, value: QColorSpace.TransformModel) -> None:
    """
    Writes Qt's data member 'QColorSpace::TransformModel
    QColorSpacePrivate::transformModel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QColorSpace.TransformModel):
      raise TypeException(
          'transformModel', value, QColorSpace.TransformModel)
    #  writes the data member QColorSpace::TransformModel
    #      QColorSpacePrivate::transformModel
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate14transformModel', value.value,
    )

  @colorModel.SET
  def _setColorModel(self, value: QColorSpace.ColorModel) -> None:
    """
    Writes Qt's data member 'QColorSpace::ColorModel
    QColorSpacePrivate::colorModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QColorSpace.ColorModel):
      raise TypeException('colorModel', value, QColorSpace.ColorModel)
    #  writes the data member QColorSpace::ColorModel
    #      QColorSpacePrivate::colorModel
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate10colorModel', value.value,
    )

  @gamma.SET
  def _setGamma(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorSpacePrivate::gamma'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('gamma', value, int, float)
    #  writes the data member float QColorSpacePrivate::gamma
    self.uglySide.call('ritual_set_18QColorSpacePrivate5gamma', value)

  @whitePoint.SET
  def _setWhitePoint(self, value: QColorVector) -> None:
    """
    Writes Qt's data member 'QColorVector QColorSpacePrivate::whitePoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QColorVector
    if not isinstance(value, QColorVector):
      raise TypeException('whitePoint', value, QColorVector)
    #  writes the data member QColorVector QColorSpacePrivate::whitePoint
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate10whitePoint', self._valueOf(value),
    )

  @toXyz.SET
  def _setToXyz(self, value: QColorMatrix) -> None:
    """
    Writes Qt's data member 'QColorMatrix QColorSpacePrivate::toXyz'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QColorMatrix
    if not isinstance(value, QColorMatrix):
      raise TypeException('toXyz', value, QColorMatrix)
    #  writes the data member QColorMatrix QColorSpacePrivate::toXyz
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate5toXyz', self._valueOf(value),
    )

  @chad.SET
  def _setChad(self, value: QColorMatrix) -> None:
    """
    Writes Qt's data member 'QColorMatrix QColorSpacePrivate::chad'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QColorMatrix
    if not isinstance(value, QColorMatrix):
      raise TypeException('chad', value, QColorMatrix)
    #  writes the data member QColorMatrix QColorSpacePrivate::chad
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate4chad', self._valueOf(value),
    )

  @isPcsLab.SET
  def _setIsPcsLab(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QColorSpacePrivate::isPcsLab'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isPcsLab', value, bool)
    #  writes the data member bool QColorSpacePrivate::isPcsLab
    self.uglySide.call('ritual_set_18QColorSpacePrivate8isPcsLab', value)

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QColorSpacePrivate::description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QColorSpacePrivate::description
    self.uglySide.call('ritual_set_18QColorSpacePrivate11description', value)

  @userDescription.SET
  def _setUserDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QColorSpacePrivate::userDescription'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userDescription', value, str)
    #  writes the data member QString QColorSpacePrivate::userDescription
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate15userDescription', value,
    )

  @iccProfile.SET
  def _setIccProfile(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QColorSpacePrivate::iccProfile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('iccProfile', value, QByteArray)
    #  writes the data member QByteArray QColorSpacePrivate::iccProfile
    self.uglySide.call(
        'ritual_set_18QColorSpacePrivate10iccProfile', self._valueOf(value),
    )

  def setToXyzMatrix(self) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::setToXyzMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#setToXyzMatrix
    """
    #  void QColorSpacePrivate::setToXyzMatrix()
    self.uglySide.call('ritual_ZN18QColorSpacePrivate14setToXyzMatrixEv')

  def setTransferFunction(self) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::setTransferFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#setTransferFunction
    """
    #  void QColorSpacePrivate::setTransferFunction()
    self.uglySide.call(
        'ritual_ZN18QColorSpacePrivate19setTransferFunctionEv',
    )

  @overload(QList['quint16'])
  def setTransferFunctionTable(
      self,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::setTransferFunctionTable(const
    QList<uint16_t> &transferFunctionTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#setTransferFunctionTable

    Parameters
    ----------

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QColorSpacePrivate::setTransferFunctionTable(const
    #      QList<uint16_t> &transferFunctionTable)
    self.uglySide.call(
        'ritual_ZN18QColorSpacePrivate24setTransferFunctionTableERK5QListIt'
        'E',
        self._valueOf(transferFunctionTable),
    )

  @overload(QList['quint16'], QList['quint16'], QList['quint16'])
  def setTransferFunctionTables(
      self,
      redTransferFunctionTable: QList['quint16'],
      greenTransferFunctionTable: QList['quint16'],
      blueTransferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::setTransferFunctionTables(const
    QList<uint16_t> &redTransferFunctionTable, const QList<uint16_t>
    &greenTransferFunctionTable, const QList<uint16_t>
    &blueTransferFunctionTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#setTransferFunctionTables

    Parameters
    ----------

    redTransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    greenTransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    blueTransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QColorSpacePrivate::setTransferFunctionTables(const
    #      QList<uint16_t> &redTransferFunctionTable, const QList<uint16_t>
    #      &greenTransferFunctionTable, const QList<uint16_t>
    #      &blueTransferFunctionTable)
    self.uglySide.call(
        'ritual_ZN18QColorSpacePrivate25setTransferFunctionTablesERK5QListI'
        'tES3_S3_',
        self._valueOf(redTransferFunctionTable),
        self._valueOf(greenTransferFunctionTable),
        self._valueOf(blueTransferFunctionTable),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColorSpacePrivate:
    """
    Gives a new QColorSpacePrivate made by Qt's copy constructor: a C++
    QColorSpacePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QColorSpacePrivate(self)

  def __deepcopy__(self, memo: dict) -> QColorSpacePrivate:
    """As '__copy__': C++ copies a QColorSpacePrivate whole."""
    return QColorSpacePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate
    """
    #  QColorSpacePrivate::QColorSpacePrivate()
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QColorSpacePrivateC1Ev',
    ))

  @overload(QColorSpace.NamedColorSpace)
  def __init__(self, namedColorSpace: QColorSpace.NamedColorSpace) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(QColorSpace::NamedColorSpace
    namedColorSpace)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    namedColorSpace : QColorSpace.NamedColorSpace
      Passed on as its number.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(QColorSpace::NamedColorSpace
    #      namedColorSpace)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1EN11QColorSpace15NamedColorSpaceE',
        namedColorSpace.value,
    ))

  @overload(QColorSpace.Primaries, QColorSpace.TransferFunction, float)
  def __init__(
      self,
      primaries: QColorSpace.Primaries,
      transferFunction: QColorSpace.TransferFunction,
      gamma: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(QColorSpace::Primaries primaries,
    QColorSpace::TransferFunction transferFunction, float gamma)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    primaries : QColorSpace.Primaries
      Passed on as its number.

    transferFunction : QColorSpace.TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(QColorSpace::Primaries
    #      primaries, QColorSpace::TransferFunction transferFunction, float
    #      gamma)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1EN11QColorSpace9PrimariesENS0_16Tra'
        'nsferFunctionEf',
        primaries.value, transferFunction.value, gamma,
    ))

  @overload(QColorSpace.Primaries, QList['quint16'])
  def __init__(
      self,
      primaries: QColorSpace.Primaries,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(QColorSpace::Primaries primaries,
    const QList<uint16_t> &transferFunctionTable)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    primaries : QColorSpace.Primaries
      Passed on as its number.

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(QColorSpace::Primaries
    #      primaries, const QList<uint16_t> &transferFunctionTable)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1EN11QColorSpace9PrimariesERK5QListI'
        'tE',
        primaries.value, self._valueOf(transferFunctionTable),
    ))

  @overload(QColorSpace.PrimaryPoints, QColorSpace.TransferFunction, float)
  def __init__(
      self,
      primaries: QColorSpace.PrimaryPoints,
      transferFunction: QColorSpace.TransferFunction,
      gamma: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(const QColorSpace::PrimaryPoints
    &primaries, QColorSpace::TransferFunction transferFunction, float
    gamma)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    primaries : QColorSpace.PrimaryPoints
      Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
      which stays Python's own.

    transferFunction : QColorSpace.TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(const
    #      QColorSpace::PrimaryPoints &primaries,
    #      QColorSpace::TransferFunction transferFunction, float gamma)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1ERKN11QColorSpace13PrimaryPointsENS'
        '0_16TransferFunctionEf',
        self._valueOf(primaries), transferFunction.value, gamma,
    ))

  @overload(QColorSpace.PrimaryPoints, QList['quint16'])
  def __init__(
      self,
      primaries: QColorSpace.PrimaryPoints,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(const QColorSpace::PrimaryPoints
    &primaries, const QList<uint16_t> &transferFunctionTable)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    primaries : QColorSpace.PrimaryPoints
      Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
      which stays Python's own.

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(const
    #      QColorSpace::PrimaryPoints &primaries, const QList<uint16_t>
    #      &transferFunctionTable)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1ERKN11QColorSpace13PrimaryPointsERK'
        '5QListItE',
        self._valueOf(primaries), self._valueOf(transferFunctionTable),
    ))

  @overload(
      QColorSpace.PrimaryPoints, QList['quint16'], QList['quint16'],
      QList['quint16'],
  )
  def __init__(
      self,
      primaries: QColorSpace.PrimaryPoints,
      redTransferFunctionTable: QList['quint16'],
      greenTransferFunctionTable: QList['quint16'],
      blueRransferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(const QColorSpace::PrimaryPoints
    &primaries, const QList<uint16_t> &redTransferFunctionTable, const
    QList<uint16_t> &greenTransferFunctionTable, const QList<uint16_t>
    &blueRransferFunctionTable)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    primaries : QColorSpace.PrimaryPoints
      Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
      which stays Python's own.

    redTransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    greenTransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    blueRransferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(const
    #      QColorSpace::PrimaryPoints &primaries, const QList<uint16_t>
    #      &redTransferFunctionTable, const QList<uint16_t>
    #      &greenTransferFunctionTable, const QList<uint16_t>
    #      &blueRransferFunctionTable)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1ERKN11QColorSpace13PrimaryPointsERK'
        '5QListItES7_S7_',
        self._valueOf(primaries), self._valueOf(redTransferFunctionTable),
        self._valueOf(greenTransferFunctionTable),
        self._valueOf(blueRransferFunctionTable),
    ))

  @overload(QPointF, QColorSpace.TransferFunction, float)
  def __init__(
      self,
      whitePoint: QPointF,
      transferFunction: QColorSpace.TransferFunction,
      gamma: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(QPointF whitePoint,
    QColorSpace::TransferFunction transferFunction, float gamma)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    transferFunction : QColorSpace.TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(QPointF whitePoint,
    #      QColorSpace::TransferFunction transferFunction, float gamma)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QColorSpacePrivateC1E7QPointFN11QColorSpace16TransferFu'
        'nctionEf',
        self._valueOf(whitePoint, 'QPointF'), transferFunction.value, gamma,
    ))

  @overload(QPointF, QList['quint16'])
  def __init__(
      self,
      whitePoint: QPointF,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(QPointF whitePoint, const
    QList<uint16_t> &transferFunctionTable)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(QPointF whitePoint, const
    #      QList<uint16_t> &transferFunctionTable)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QColorSpacePrivateC1E7QPointFRK5QListItE',
        self._valueOf(whitePoint, 'QPointF'),
        self._valueOf(transferFunctionTable),
    ))

  @overload(THIS)
  def __init__(self, other: QColorSpacePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QColorSpacePrivate::QColorSpacePrivate(const QColorSpacePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#QColorSpacePrivate

    Parameters
    ----------

    other : QColorSpacePrivate
      Passed on as a value: Qt reads the C++ QColorSpacePrivate, which stays
      Python's own.
    """
    #  QColorSpacePrivate::QColorSpacePrivate(const QColorSpacePrivate
    #      &other)
    self._noteCreation(QColorSpacePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QColorSpacePrivateC1ERKS_',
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspaceprivate.html#initialize
    """
    #  void QColorSpacePrivate::initialize()
    self.uglySide.call('ritual_ZN18QColorSpacePrivate10initializeEv')

  def identifyColorSpace(self) -> None:
    """
    Calls Qt's 'void QColorSpacePrivate::identifyColorSpace()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html#identifyColorSpace
    """
    #  void QColorSpacePrivate::identifyColorSpace()
    self.uglySide.call('ritual_ZN18QColorSpacePrivate18identifyColorSpaceEv')

  def clearElementListProcessingForEdit(self) -> None:
    """
    Calls Qt's 'void
    QColorSpacePrivate::clearElementListProcessingForEdit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspaceprivate.html
    """
    #  void QColorSpacePrivate::clearElementListProcessingForEdit()
    self.uglySide.call(
        'ritual_ZN18QColorSpacePrivate33clearElementListProcessingForEditEv',
    )
