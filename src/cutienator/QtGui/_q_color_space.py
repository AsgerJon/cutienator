"""
QColorSpace binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qcolorspace.h, Qt 6.12.0. Changes made here are lost, save
#  'PrimaryPoints.fromPrimaries', 'PrimaryPoints.__doc__', written by hand on
#  2026-12-12, and '__init__', 'setPrimaries', 'setTransferFunction',
#  'withTransferFunction', written by hand on 2026-12-23, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray, QDebug, QPointF
  from . import QColorTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']
  QPointF = WAIT['QPointF']


class QColorSpace(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorSpace: a plain Python object standing in front
  of one C++ QColorSpace.

  C++ hands a QColorSpace around as a copy, so every C++ QColorSpace behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColorSpace that has a ritual and that Python can
  call so far, 26 names in all: 'swap', 'primaries', 'transferFunction',
  'gamma', 'description', 'setDescription', 'setTransferFunction',
  'setTransferFunctions', 'withTransferFunction', 'withTransferFunctions',
  'setPrimaries', 'setWhitePoint', 'whitePoint', 'setPrimaryPoints',
  'primaryPoints', 'transformModel', 'colorModel', 'detach', 'isValid',
  'isValidTarget', '__eq__', '__ne__', 'fromIccProfile', 'iccProfile',
  'transformationToColorSpace', '__rlshift__'. It can be made from Python, in
  12 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorSpace::~QColorSpace()': the destructor: Python removes its
    C++ QColorSpace by it, and has no other use for it.
  - Qt's 'QColorSpace &QColorSpace::operator=(const QColorSpace
    &colorSpace)': assignment: Python binds a name and has no operator for
    it.
  - Qt's 'QColorSpace::QColorSpace(QColorSpace &&colorSpace)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QColorSpace &QColorSpace::operator=(QColorSpace &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QColorSpace::operator QVariant() const': an operator
    Python has no name for.

  What has no ritual
  ------------------

  4 of the 50 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QColorSpace is created at the first use, not by
    'QColorSpace(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorSpace back gives a copy the ritual made for
    Python, in a new cute QColorSpace.
  """

  #  The enums Qt writes inside QColorSpace, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ColorModel(CuteNum, scoped=True):
    """
    The enum 'QColorSpace::ColorModel' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Undefined = Kee[int](0)
    Rgb = Kee[int](1)
    Gray = Kee[int](2)
    Cmyk = Kee[int](3)

  class NamedColorSpace(CuteNum):
    """
    The enum 'QColorSpace::NamedColorSpace' of Qt, with the 8 names Qt gives
    in it.
    """

    SRgb = Kee[int](1)
    SRgbLinear = Kee[int](2)
    AdobeRgb = Kee[int](3)
    DisplayP3 = Kee[int](4)
    ProPhotoRgb = Kee[int](5)
    Bt2020 = Kee[int](6)
    Bt2100Pq = Kee[int](7)
    Bt2100Hlg = Kee[int](8)

  class Primaries(CuteNum, scoped=True):
    """
    The enum 'QColorSpace::Primaries' of Qt, with the 6 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    Custom = Kee[int](0)
    SRgb = Kee[int](1)
    AdobeRgb = Kee[int](2)
    DciP3D65 = Kee[int](3)
    ProPhotoRgb = Kee[int](4)
    Bt2020 = Kee[int](5)

  class TransferFunction(CuteNum, scoped=True):
    """
    The enum 'QColorSpace::TransferFunction' of Qt, with the 8 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Custom = Kee[int](0)
    Linear = Kee[int](1)
    Gamma = Kee[int](2)
    SRgb = Kee[int](3)
    ProPhotoRgb = Kee[int](4)
    Bt2020 = Kee[int](5)
    St2084 = Kee[int](6)
    Hlg = Kee[int](7)

  class TransformModel(CuteNum, scoped=True):
    """
    The enum 'QColorSpace::TransformModel' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    ThreeComponentMatrix = Kee[int](0)
    ElementListProcessing = Kee[int](1)

  #  The classes Qt writes inside QColorSpace, each a class in here as in
  #  C++.

  class PrimaryPoints(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QColorSpace::PrimaryPoints: a plain Python object
    standing in front of one C++ QColorSpace::PrimaryPoints.

    C++ hands a QColorSpace::PrimaryPoints around as a copy, so every C++
    QColorSpace::PrimaryPoints behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QColorSpace::PrimaryPoints that has a ritual and
    that Python can call so far, 2 names in all: 'isValid', 'fromPrimaries'.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QColorSpace::PrimaryPoints that Python can read are attributes, 4
    in all: 'whitePoint', 'redPoint', 'greenPoint', 'bluePoint'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QColorSpace::PrimaryPoints::~PrimaryPoints()': the destructor:
      Python removes its C++ QColorSpace::PrimaryPoints by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QColorSpace::PrimaryPoints is created at the first use, not by
      'QColorSpace::PrimaryPoints(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QColorSpace::PrimaryPoints back gives a copy the
      ritual made for Python, in a new cute QColorSpace::PrimaryPoints.
    - Qt's 'fromPrimaries', which takes the enum 'QColorSpace.Primaries' of
      the class this one is written inside, is written by hand: no signature
      in here can name that enum while the class is being made, so the
      function checks what it is handed itself, and refuses anything else
      with 'TypeException', and 'Custom', which names no points, with
      'ValueError'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QColorSpace::PrimaryPoints'

    #  Qt's '~QColorSpace::PrimaryPoints()'. Naming it makes this a value
    #  class: Python owns every C++ QColorSpace::PrimaryPoints behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QColorSpace13PrimaryPointsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QColorSpace::PrimaryPoints, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    whitePoint = Field()
    redPoint = Field()
    greenPoint = Field()
    bluePoint = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @whitePoint.GET
    def _getWhitePoint(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QColorSpace::PrimaryPoints::whitePoint'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QColorSpace::PrimaryPoints. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QColorSpace::PrimaryPoints::whitePoint
      address = self.uglySide.call(
          'ritual_get_11QColorSpace13PrimaryPoints10whitePoint',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @redPoint.GET
    def _getRedPoint(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QColorSpace::PrimaryPoints::redPoint'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QColorSpace::PrimaryPoints. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QColorSpace::PrimaryPoints::redPoint
      address = self.uglySide.call(
          'ritual_get_11QColorSpace13PrimaryPoints8redPoint',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @greenPoint.GET
    def _getGreenPoint(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QColorSpace::PrimaryPoints::greenPoint'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QColorSpace::PrimaryPoints. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QColorSpace::PrimaryPoints::greenPoint
      address = self.uglySide.call(
          'ritual_get_11QColorSpace13PrimaryPoints10greenPoint',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @bluePoint.GET
    def _getBluePoint(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QColorSpace::PrimaryPoints::bluePoint'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QColorSpace::PrimaryPoints. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QColorSpace::PrimaryPoints::bluePoint
      address = self.uglySide.call(
          'ritual_get_11QColorSpace13PrimaryPoints9bluePoint',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QColorSpace::PrimaryPoints::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspace-primarypoints.html#isValid
      """
      #  bool QColorSpace::PrimaryPoints::isValid() const
      return self.uglySide.call(
          'ritual_ZNK11QColorSpace13PrimaryPoints7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @whitePoint.SET
    def _setWhitePoint(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QColorSpace::PrimaryPoints::whitePoint'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('whitePoint', value, QPointF)
      #  writes the data member QPointF
      #      QColorSpace::PrimaryPoints::whitePoint
      self.uglySide.call(
          'ritual_set_11QColorSpace13PrimaryPoints10whitePoint',
          self._valueOf(value),
      )

    @redPoint.SET
    def _setRedPoint(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF QColorSpace::PrimaryPoints::redPoint'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('redPoint', value, QPointF)
      #  writes the data member QPointF QColorSpace::PrimaryPoints::redPoint
      self.uglySide.call(
          'ritual_set_11QColorSpace13PrimaryPoints8redPoint',
          self._valueOf(value),
      )

    @greenPoint.SET
    def _setGreenPoint(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QColorSpace::PrimaryPoints::greenPoint'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('greenPoint', value, QPointF)
      #  writes the data member QPointF
      #      QColorSpace::PrimaryPoints::greenPoint
      self.uglySide.call(
          'ritual_set_11QColorSpace13PrimaryPoints10greenPoint',
          self._valueOf(value),
      )

    @bluePoint.SET
    def _setBluePoint(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QColorSpace::PrimaryPoints::bluePoint'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('bluePoint', value, QPointF)
      #  writes the data member QPointF QColorSpace::PrimaryPoints::bluePoint
      self.uglySide.call(
          'ritual_set_11QColorSpace13PrimaryPoints9bluePoint',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrimaryPoints:
      """
      Gives a new QColorSpace::PrimaryPoints made by Qt's copy constructor: a
      C++ QColorSpace::PrimaryPoints of its own, which Python owns, holding
      what this one holds.
      """
      return QColorSpace.PrimaryPoints(self)

    def __deepcopy__(self, memo: dict) -> PrimaryPoints:
      """As '__copy__': C++ copies a QColorSpace::PrimaryPoints whole."""
      return QColorSpace.PrimaryPoints(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QColorSpace::PrimaryPoints::PrimaryPoints()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspace-primarypoints.html#PrimaryPoints
      """
      #  QColorSpace::PrimaryPoints::PrimaryPoints()
      self._noteCreation(QColorSpace.PrimaryPoints, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QColorSpace13PrimaryPointsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QColorSpace.PrimaryPoints) -> None:
      """
      Calls Qt's 'QColorSpace::PrimaryPoints::PrimaryPoints(const
      QColorSpace::PrimaryPoints &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspace-primarypoints.html#PrimaryPoints

      Parameters
      ----------

      other : QColorSpace.PrimaryPoints
        Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
        which stays Python's own.
      """
      #  QColorSpace::PrimaryPoints::PrimaryPoints(const
      #      QColorSpace::PrimaryPoints &other)
      self._noteCreation(QColorSpace.PrimaryPoints, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QColorSpace13PrimaryPointsC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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

    @staticmethod
    def fromPrimaries(
        primaries: QColorSpace.Primaries,
    ) -> QColorSpace.PrimaryPoints:
      """
      Calls Qt's 'PrimaryPoints QColorSpace::PrimaryPoints::fromPrimaries(
      Primaries primaries)': the four points of a set of primaries Qt
      knows by its name, as 'QColorSpace.PrimaryPoints.fromPrimaries(
      QColorSpace.Primaries.SRgb)'. Written by hand: the enum is
      'QColorSpace.Primaries', of the class this one is written inside,
      which no signature in here can name while that class is being made,
      so the function checks what it is handed itself, at the call.

      Qt's own words:
      https://doc.qt.io/qt-6/qcolorspace-primarypoints.html#fromPrimaries

      Parameters
      ----------

      primaries : QColorSpace.Primaries
        Passed on as its number. 'QColorSpace.Primaries.Custom' names no
        points, and Qt's function has none to give for it (C++ marks the
        place unreachable), so it is refused before C++.

      Returns
      -------

      QColorSpace.PrimaryPoints
        A new cute QColorSpace.PrimaryPoints around the copy Qt gave back.
        Python owns it.

      Raises
      ------

      TypeException
        'primaries' is no member of 'QColorSpace.Primaries'.

      ValueError
        'primaries' is 'QColorSpace.Primaries.Custom'.
      """
      if not isinstance(primaries, QColorSpace.Primaries):
        raise TypeException('primaries', primaries, QColorSpace.Primaries)
      if primaries is QColorSpace.Primaries.Custom:
        infoSpec = """'QColorSpace.Primaries.Custom' names no points: Qt's
        'fromPrimaries' gives the points of the primaries it knows by name
        alone, and C++ marks the place of 'Custom' unreachable. Make the
        points of custom primaries with 'QColorSpace.PrimaryPoints()' and
        set them."""
        raise ValueError(' '.join(infoSpec.split()))
      #  PrimaryPoints QColorSpace::PrimaryPoints::fromPrimaries(Primaries
      #      primaries)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN11QColorSpace13PrimaryPoints13fromPrimariesENS_9Prima'
          'riesE',
          primaries.value,
      )
      return QColorSpace.PrimaryPoints._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray)
  def fromIccProfile(iccProfile: QByteArray) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace QColorSpace::fromIccProfile(const QByteArray
    &iccProfile)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#fromIccProfile

    Parameters
    ----------

    iccProfile : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QColorSpace::fromIccProfile(const QByteArray &iccProfile)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpace14fromIccProfileERK10QByteArray',
        CuteMixin._valueOf(iccProfile),
    )
    return QColorSpace._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorSpace'

  #  What C++ makes a QColorSpace of, unasked, where a QColorSpace is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QColorSpace is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QColorSpace.NamedColorSpace',)

  #  Qt's '~QColorSpace()'. Naming it makes this a value class: Python owns
  #  every C++ QColorSpace behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QColorSpaceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def primaries(self) -> Primaries:
    """
    Calls Qt's 'Primaries QColorSpace::primaries() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#primaries

    Returns
    -------

    Primaries
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Primaries(number)' gives.
    """
    #  Primaries QColorSpace::primaries() const
    return QColorSpace.Primaries(self.uglySide.call(
        'ritual_ZNK11QColorSpace9primariesEv',
    ))

  def transferFunction(self) -> TransferFunction:
    """
    Calls Qt's 'TransferFunction QColorSpace::transferFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#transferFunction

    Returns
    -------

    TransferFunction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TransferFunction(number)'
      gives.
    """
    #  TransferFunction QColorSpace::transferFunction() const
    return QColorSpace.TransferFunction(self.uglySide.call(
        'ritual_ZNK11QColorSpace16transferFunctionEv',
    ))

  def gamma(self) -> float:
    """
    Calls Qt's 'float QColorSpace::gamma() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#gamma
    """
    #  float QColorSpace::gamma() const
    return self.uglySide.call('ritual_ZNK11QColorSpace5gammaEv')

  def description(self) -> str:
    """
    Calls Qt's 'QString QColorSpace::description() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#description

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QColorSpace::description() const
    return self.uglySide.call('ritual_ZNK11QColorSpace11descriptionEv')

  @overload(TransferFunction)
  @overload(TransferFunction, float)
  def withTransferFunction(
      self,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace
    QColorSpace::withTransferFunction(TransferFunction transferFunction,
    float gamma) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#withTransferFunction

    Parameters
    ----------

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QColorSpace::withTransferFunction(TransferFunction
    #      transferFunction, float gamma) const
    CuteMixin._refuseNameless(transferFunction)
    address = self.uglySide.call(
        'ritual_ZNK11QColorSpace20withTransferFunctionENS_16TransferFunctio'
        'nEf',
        transferFunction.value, gamma,
    )
    return QColorSpace._cuteOwning(address)

  @overload(QList['quint16'])
  def withTransferFunction(
      self,
      transferFunctionTable: QList['quint16'],
  ) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace QColorSpace::withTransferFunction(const
    QList<uint16_t> &transferFunctionTable) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#withTransferFunction

    Parameters
    ----------

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QColorSpace::withTransferFunction(const QList<uint16_t>
    #      &transferFunctionTable) const
    address = self.uglySide.call(
        'ritual_ZNK11QColorSpace20withTransferFunctionERK5QListItE',
        self._valueOf(transferFunctionTable),
    )
    return QColorSpace._cuteOwning(address)

  @overload(QList['quint16'], QList['quint16'], QList['quint16'])
  def withTransferFunctions(
      self,
      redTransferFunctionTable: QList['quint16'],
      greenTransferFunctionTable: QList['quint16'],
      blueTransferFunctionTable: QList['quint16'],
  ) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace QColorSpace::withTransferFunctions(const
    QList<uint16_t> &redTransferFunctionTable, const QList<uint16_t>
    &greenTransferFunctionTable, const QList<uint16_t>
    &blueTransferFunctionTable) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#withTransferFunctions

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

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QColorSpace::withTransferFunctions(const QList<uint16_t>
    #      &redTransferFunctionTable, const QList<uint16_t>
    #      &greenTransferFunctionTable, const QList<uint16_t>
    #      &blueTransferFunctionTable) const
    address = self.uglySide.call(
        'ritual_ZNK11QColorSpace21withTransferFunctionsERK5QListItES3_S3_',
        self._valueOf(redTransferFunctionTable),
        self._valueOf(greenTransferFunctionTable),
        self._valueOf(blueTransferFunctionTable),
    )
    return QColorSpace._cuteOwning(address)

  def whitePoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QColorSpace::whitePoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#whitePoint

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QColorSpace::whitePoint() const
    address = self.uglySide.call('ritual_ZNK11QColorSpace10whitePointEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def primaryPoints(self) -> PrimaryPoints:
    """
    Calls Qt's 'PrimaryPoints QColorSpace::primaryPoints() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#primaryPoints

    Returns
    -------

    PrimaryPoints
      A new cute QColorSpace::PrimaryPoints around the copy Qt gave back.
      Python owns it.
    """
    #  PrimaryPoints QColorSpace::primaryPoints() const
    address = self.uglySide.call('ritual_ZNK11QColorSpace13primaryPointsEv')
    return QColorSpace.PrimaryPoints._cuteOwning(address)

  def transformModel(self) -> TransformModel:
    """
    Calls Qt's 'TransformModel QColorSpace::transformModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#transformModel

    Returns
    -------

    TransformModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TransformModel(number)'
      gives.
    """
    #  TransformModel QColorSpace::transformModel() const
    return QColorSpace.TransformModel(self.uglySide.call(
        'ritual_ZNK11QColorSpace14transformModelEv',
    ))

  def colorModel(self) -> ColorModel:
    """
    Calls Qt's 'ColorModel QColorSpace::colorModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#colorModel

    Returns
    -------

    ColorModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ColorModel(number)'
      gives.
    """
    #  ColorModel QColorSpace::colorModel() const
    return QColorSpace.ColorModel(self.uglySide.call(
        'ritual_ZNK11QColorSpace10colorModelEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QColorSpace::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#isValid
    """
    #  bool QColorSpace::isValid() const
    return self.uglySide.call('ritual_ZNK11QColorSpace7isValidEv')

  def isValidTarget(self) -> bool:
    """
    Calls Qt's 'bool QColorSpace::isValidTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#isValidTarget
    """
    #  bool QColorSpace::isValidTarget() const
    return self.uglySide.call('ritual_ZNK11QColorSpace13isValidTargetEv')

  def iccProfile(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QColorSpace::iccProfile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#iccProfile

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QColorSpace::iccProfile() const
    address = self.uglySide.call('ritual_ZNK11QColorSpace10iccProfileEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(THIS)
  def transformationToColorSpace(
      self,
      colorspace: QColorSpace,
  ) -> QColorTransform:
    """
    Calls Qt's 'QColorTransform QColorSpace::transformationToColorSpace(const
    QColorSpace &colorspace) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#transformationToColorSpace

    Parameters
    ----------

    colorspace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    Returns
    -------

    QColorTransform
      A new cute QColorTransform around the copy Qt gave back. Python owns
      it.
    """
    #  QColorTransform QColorSpace::transformationToColorSpace(const
    #      QColorSpace &colorspace) const
    address = self.uglySide.call(
        'ritual_ZNK11QColorSpace26transformationToColorSpaceERKS_',
        self._valueOf(colorspace),
    )
    from . import QColorTransform
    return QColorTransform._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setDescription(self, description: str) -> None:
    """
    Calls Qt's 'void QColorSpace::setDescription(const QString
    &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#setDescription

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QColorSpace::setDescription(const QString &description)
    self.uglySide.call(
        'ritual_ZN11QColorSpace14setDescriptionERK7QString', description,
    )

  @overload(TransferFunction)
  @overload(TransferFunction, float)
  def setTransferFunction(
      self,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> None:
    """
    Calls Qt's 'void QColorSpace::setTransferFunction(TransferFunction
    transferFunction, float gamma)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#setTransferFunction

    Parameters
    ----------

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  void QColorSpace::setTransferFunction(TransferFunction
    #      transferFunction, float gamma)
    CuteMixin._refuseNameless(transferFunction)
    self.uglySide.call(
        'ritual_ZN11QColorSpace19setTransferFunctionENS_16TransferFunctionE'
        'f',
        transferFunction.value, gamma,
    )

  @overload(QList['quint16'])
  def setTransferFunction(
      self,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'void QColorSpace::setTransferFunction(const QList<uint16_t>
    &transferFunctionTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#setTransferFunction

    Parameters
    ----------

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QColorSpace::setTransferFunction(const QList<uint16_t>
    #      &transferFunctionTable)
    self.uglySide.call(
        'ritual_ZN11QColorSpace19setTransferFunctionERK5QListItE',
        self._valueOf(transferFunctionTable),
    )

  @overload(QList['quint16'], QList['quint16'], QList['quint16'])
  def setTransferFunctions(
      self,
      redTransferFunctionTable: QList['quint16'],
      greenTransferFunctionTable: QList['quint16'],
      blueTransferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'void QColorSpace::setTransferFunctions(const QList<uint16_t>
    &redTransferFunctionTable, const QList<uint16_t>
    &greenTransferFunctionTable, const QList<uint16_t>
    &blueTransferFunctionTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolorspace.html#setTransferFunctions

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
    #  void QColorSpace::setTransferFunctions(const QList<uint16_t>
    #      &redTransferFunctionTable, const QList<uint16_t>
    #      &greenTransferFunctionTable, const QList<uint16_t>
    #      &blueTransferFunctionTable)
    self.uglySide.call(
        'ritual_ZN11QColorSpace20setTransferFunctionsERK5QListItES3_S3_',
        self._valueOf(redTransferFunctionTable),
        self._valueOf(greenTransferFunctionTable),
        self._valueOf(blueTransferFunctionTable),
    )

  @overload(Primaries)
  def setPrimaries(self, primariesId: Primaries) -> None:
    """
    Calls Qt's 'void QColorSpace::setPrimaries(Primaries primariesId)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#setPrimaries

    Parameters
    ----------

    primariesId : Primaries
      Passed on as its number.
    """
    #  void QColorSpace::setPrimaries(Primaries primariesId)
    CuteMixin._refuseNameless(primariesId)
    self.uglySide.call(
        'ritual_ZN11QColorSpace12setPrimariesENS_9PrimariesE',
        primariesId.value,
    )

  @overload(QPointF, QPointF, QPointF, QPointF)
  def setPrimaries(
      self,
      whitePoint: QPointF,
      redPoint: QPointF,
      greenPoint: QPointF,
      bluePoint: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QColorSpace::setPrimaries(const QPointF &whitePoint,
    const QPointF &redPoint, const QPointF &greenPoint, const QPointF
    &bluePoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#setPrimaries

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    redPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    greenPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    bluePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QColorSpace::setPrimaries(const QPointF &whitePoint, const
    #      QPointF &redPoint, const QPointF &greenPoint, const QPointF
    #      &bluePoint)
    self.uglySide.call(
        'ritual_ZN11QColorSpace12setPrimariesERK7QPointFS2_S2_S2_',
        self._valueOf(whitePoint), self._valueOf(redPoint),
        self._valueOf(greenPoint), self._valueOf(bluePoint),
    )

  @overload(QPointF)
  def setWhitePoint(self, whitePoint: QPointF) -> None:
    """
    Calls Qt's 'void QColorSpace::setWhitePoint(QPointF whitePoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#setWhitePoint

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QColorSpace::setWhitePoint(QPointF whitePoint)
    self.uglySide.call(
        'ritual_ZN11QColorSpace13setWhitePointE7QPointF',
        self._valueOf(whitePoint),
    )

  @overload(PrimaryPoints)
  def setPrimaryPoints(self, primaryPoints: PrimaryPoints) -> None:
    """
    Calls Qt's 'void QColorSpace::setPrimaryPoints(const PrimaryPoints
    &primaryPoints)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#setPrimaryPoints

    Parameters
    ----------

    primaryPoints : PrimaryPoints
      Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
      which stays Python's own.
    """
    #  void QColorSpace::setPrimaryPoints(const PrimaryPoints &primaryPoints)
    self.uglySide.call(
        'ritual_ZN11QColorSpace16setPrimaryPointsERKNS_13PrimaryPointsE',
        self._valueOf(primaryPoints),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColorSpace:
    """
    Gives a new QColorSpace made by Qt's copy constructor: a C++ QColorSpace
    of its own, which Python owns, holding what this one holds.
    """
    return QColorSpace(self)

  def __deepcopy__(self, memo: dict) -> QColorSpace:
    """As '__copy__': C++ copies a QColorSpace whole."""
    return QColorSpace(self)

  @overload(THIS)
  def __eq__(self, colorSpace2: QColorSpace) -> bool:
    """
    Calls Qt's 'bool operator==(const QColorSpace &colorSpace1, const
    QColorSpace &colorSpace2)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#operator==

    Parameters
    ----------

    colorSpace2 : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.
    """
    #  bool operator==(const QColorSpace &colorSpace1, const QColorSpace
    #      &colorSpace2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK11QColorSpaceS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(colorSpace2),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, colorSpace2: QColorSpace) -> bool:
    """
    Calls Qt's 'bool operator!=(const QColorSpace &colorSpace1, const
    QColorSpace &colorSpace2)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#operator!=

    Parameters
    ----------

    colorSpace2 : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.
    """
    #  bool operator!=(const QColorSpace &colorSpace1, const QColorSpace
    #      &colorSpace2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK11QColorSpaceS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(colorSpace2),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, dbg: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug dbg, const QColorSpace
    &colorSpace)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#operator<<

    Parameters
    ----------

    dbg : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug dbg, const QColorSpace &colorSpace)
    address = Rituals.callFrom(
        'QtGui', 'ritual_Zls6QDebugRK11QColorSpace',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QColorSpace::QColorSpace()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace
    """
    #  QColorSpace::QColorSpace()
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1Ev',
    ))

  @overload(NamedColorSpace)
  def __init__(self, namedColorSpace: NamedColorSpace) -> None:
    """
    Notes what was given, for Qt's 'QColorSpace::QColorSpace(NamedColorSpace
    namedColorSpace)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    namedColorSpace : NamedColorSpace
      Passed on as its number.
    """
    #  QColorSpace::QColorSpace(NamedColorSpace namedColorSpace)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1ENS_15NamedColorSpaceE',
        namedColorSpace.value,
    ))

  @overload(QPointF, TransferFunction)
  @overload(QPointF, TransferFunction, float)
  def __init__(
      self,
      whitePoint: QPointF,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(QPointF whitePoint, TransferFunction
    transferFunction, float gamma)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QColorSpace::QColorSpace(QPointF whitePoint, TransferFunction
    #      transferFunction, float gamma)
    CuteMixin._refuseNameless(transferFunction)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1E7QPointFNS_16TransferFunctionEf',
        self._valueOf(whitePoint), transferFunction.value, gamma,
    ))
    self._getUglySide()

  @overload(QPointF, QList['quint16'])
  def __init__(
      self,
      whitePoint: QPointF,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(QPointF whitePoint, const
    QList<uint16_t> &transferFunctionTable)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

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
    #  QColorSpace::QColorSpace(QPointF whitePoint, const QList<uint16_t>
    #      &transferFunctionTable)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1E7QPointFRK5QListItE',
        self._valueOf(whitePoint), self._valueOf(transferFunctionTable),
    ))
    self._getUglySide()

  @overload(Primaries, TransferFunction)
  @overload(Primaries, TransferFunction, float)
  def __init__(
      self,
      primaries: Primaries,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QColorSpace::QColorSpace(Primaries
    primaries, TransferFunction transferFunction, float gamma)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    primaries : Primaries
      Passed on as its number.

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QColorSpace::QColorSpace(Primaries primaries, TransferFunction
    #      transferFunction, float gamma)
    CuteMixin._refuseNameless(primaries, transferFunction)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QColorSpaceC1ENS_9PrimariesENS_16TransferFunctionEf',
        primaries.value, transferFunction.value, gamma,
    ))

  @overload(Primaries, float)
  def __init__(self, primaries: Primaries, gamma: float) -> None:
    """
    Notes what was given, for Qt's 'QColorSpace::QColorSpace(Primaries
    primaries, float gamma)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    primaries : Primaries
      Passed on as its number.

    gamma : float
      Passed on as it is.
    """
    #  QColorSpace::QColorSpace(Primaries primaries, float gamma)
    CuteMixin._refuseNameless(primaries)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1ENS_9PrimariesEf',
        primaries.value, gamma,
    ))

  @overload(Primaries, QList['quint16'])
  def __init__(
      self,
      primaries: Primaries,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(Primaries primaries, const
    QList<uint16_t> &transferFunctionTable)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    primaries : Primaries
      Passed on as its number.

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpace::QColorSpace(Primaries primaries, const QList<uint16_t>
    #      &transferFunctionTable)
    CuteMixin._refuseNameless(primaries)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1ENS_9PrimariesERK5QListItE',
        primaries.value, self._valueOf(transferFunctionTable),
    ))
    self._getUglySide()

  @overload(QPointF, QPointF, QPointF, QPointF, TransferFunction)
  @overload(QPointF, QPointF, QPointF, QPointF, TransferFunction, float)
  def __init__(
      self,
      whitePoint: QPointF,
      redPoint: QPointF,
      greenPoint: QPointF,
      bluePoint: QPointF,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(const QPointF &whitePoint, const
    QPointF &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    TransferFunction transferFunction, float gamma)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    redPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    greenPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    bluePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QColorSpace::QColorSpace(const QPointF &whitePoint, const QPointF
    #      &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    #      TransferFunction transferFunction, float gamma)
    CuteMixin._refuseNameless(transferFunction)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QColorSpaceC1ERK7QPointFS2_S2_S2_NS_16TransferFunctionE'
        'f',
        self._valueOf(whitePoint), self._valueOf(redPoint),
        self._valueOf(greenPoint), self._valueOf(bluePoint),
        transferFunction.value, gamma,
    ))
    self._getUglySide()

  @overload(PrimaryPoints, TransferFunction)
  @overload(PrimaryPoints, TransferFunction, float)
  def __init__(
      self,
      primaryPoints: PrimaryPoints,
      transferFunction: TransferFunction,
      gamma: float = 0.0,
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(const PrimaryPoints &primaryPoints,
    TransferFunction transferFunction, float gamma)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    primaryPoints : PrimaryPoints
      Passed on as a value: Qt reads the C++ QColorSpace::PrimaryPoints,
      which stays Python's own.

    transferFunction : TransferFunction
      Passed on as its number.

    gamma : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QColorSpace::QColorSpace(const PrimaryPoints &primaryPoints,
    #      TransferFunction transferFunction, float gamma)
    CuteMixin._refuseNameless(transferFunction)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QColorSpaceC1ERKNS_13PrimaryPointsENS_16TransferFunctio'
        'nEf',
        self._valueOf(primaryPoints), transferFunction.value, gamma,
    ))
    self._getUglySide()

  @overload(QPointF, QPointF, QPointF, QPointF, QList['quint16'])
  def __init__(
      self,
      whitePoint: QPointF,
      redPoint: QPointF,
      greenPoint: QPointF,
      bluePoint: QPointF,
      transferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(const QPointF &whitePoint, const
    QPointF &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    const QList<uint16_t> &transferFunctionTable)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    redPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    greenPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    bluePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    transferFunctionTable : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QColorSpace::QColorSpace(const QPointF &whitePoint, const QPointF
    #      &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    #      const QList<uint16_t> &transferFunctionTable)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1ERK7QPointFS2_S2_S2_RK5QListItE',
        self._valueOf(whitePoint), self._valueOf(redPoint),
        self._valueOf(greenPoint), self._valueOf(bluePoint),
        self._valueOf(transferFunctionTable),
    ))
    self._getUglySide()

  @overload(
      QPointF, QPointF, QPointF, QPointF, QList['quint16'], QList['quint16'],
      QList['quint16'],
  )
  def __init__(
      self,
      whitePoint: QPointF,
      redPoint: QPointF,
      greenPoint: QPointF,
      bluePoint: QPointF,
      redTransferFunctionTable: QList['quint16'],
      greenTransferFunctionTable: QList['quint16'],
      blueTransferFunctionTable: QList['quint16'],
  ) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(const QPointF &whitePoint, const
    QPointF &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    const QList<uint16_t> &redTransferFunctionTable, const QList<uint16_t>
    &greenTransferFunctionTable, const QList<uint16_t>
    &blueTransferFunctionTable)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    whitePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    redPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    greenPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    bluePoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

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
    #  QColorSpace::QColorSpace(const QPointF &whitePoint, const QPointF
    #      &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    #      const QList<uint16_t> &redTransferFunctionTable, const
    #      QList<uint16_t> &greenTransferFunctionTable, const QList<uint16_t>
    #      &blueTransferFunctionTable)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QColorSpaceC1ERK7QPointFS2_S2_S2_RK5QListItES6_S6_',
        self._valueOf(whitePoint), self._valueOf(redPoint),
        self._valueOf(greenPoint), self._valueOf(bluePoint),
        self._valueOf(redTransferFunctionTable),
        self._valueOf(greenTransferFunctionTable),
        self._valueOf(blueTransferFunctionTable),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, colorSpace: QColorSpace) -> None:
    """
    Calls Qt's 'QColorSpace::QColorSpace(const QColorSpace &colorSpace)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#QColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.
    """
    #  QColorSpace::QColorSpace(const QColorSpace &colorSpace)
    self._noteCreation(QColorSpace, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QColorSpaceC1ERKS_', self._valueOf(colorSpace),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, colorSpace: QColorSpace) -> None:
    """
    Calls Qt's 'void QColorSpace::swap(QColorSpace &colorSpace)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#swap

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QColorSpace::swap(QColorSpace &colorSpace)
    self.uglySide.call(
        'ritual_ZN11QColorSpace4swapERS_', self._valueOf(colorSpace),
    )

  def detach(self) -> None:
    """
    Calls Qt's 'void QColorSpace::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorspace.html#detach
    """
    #  void QColorSpace::detach()
    self.uglySide.call('ritual_ZN11QColorSpace6detachEv')
