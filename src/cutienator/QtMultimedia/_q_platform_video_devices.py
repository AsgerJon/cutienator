"""
QPlatformVideoDevices binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideodevices_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlatformVideoDevices to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QCameraDevice, QPlatformMediaIntegration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformMediaIntegration = WAIT['QPlatformMediaIntegration']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformVideoDevices(QObject):
  """
  The cute side of Qt's QPlatformVideoDevices: a plain Python object standing
  in front of one C++ QPlatformVideoDevices.

  It is built on the cute 'QObject', as Qt's QPlatformVideoDevices is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformVideoDevices that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr', 'videoInputs',
  'findVideoInputs', 'onVideoInputsChanged', 'updateVideoInputsCache',
  'videoInputsChanged'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QPlatformVideoDevices that Python can read are
  attributes, 1 in all: 'm_integration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformVideoDevices::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPlatformVideoDevices::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QPlatformVideoDevices::~QPlatformVideoDevices()': the destructor:
    Python never removes a C++ QPlatformVideoDevices.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformVideoDevices is created at the first use, not by
    'QPlatformVideoDevices(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformVideoDevices.
  - Qt tells when it has removed the C++ QPlatformVideoDevices. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QPlatformVideoDevices, each a class in here
  #  as in C++.

  class PrivateTag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPlatformVideoDevices::PrivateTag: a plain Python
    object standing in front of one C++ QPlatformVideoDevices::PrivateTag.

    C++ hands a QPlatformVideoDevices::PrivateTag around as a copy, so every
    C++ QPlatformVideoDevices::PrivateTag behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QPlatformVideoDevices::PrivateTag yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPlatformVideoDevices::PrivateTag::~PrivateTag()': the
      destructor: Python removes its C++ QPlatformVideoDevices::PrivateTag by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QPlatformVideoDevices::PrivateTag is created at the first use,
      not by 'QPlatformVideoDevices::PrivateTag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPlatformVideoDevices::PrivateTag back gives a copy
      the ritual made for Python, in a new cute
      QPlatformVideoDevices::PrivateTag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPlatformVideoDevices::PrivateTag'

    #  Qt's '~QPlatformVideoDevices::PrivateTag()'. Naming it makes this a
    #  value class: Python owns every C++ QPlatformVideoDevices::PrivateTag
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QPlatformVideoDevices10PrivateTagD1Ev'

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

    def __copy__(self) -> PrivateTag:
      """
      Gives a new QPlatformVideoDevices::PrivateTag made by Qt's copy
      constructor: a C++ QPlatformVideoDevices::PrivateTag of its own, which
      Python owns, holding what this one holds.
      """
      return QPlatformVideoDevices.PrivateTag(self)

    def __deepcopy__(self, memo: dict) -> PrivateTag:
      """As '__copy__': C++ copies a QPlatformVideoDevices::PrivateTag whole."""
      return QPlatformVideoDevices.PrivateTag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPlatformVideoDevices::PrivateTag::PrivateTag()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qplatformvideodevices-privatetag.html#PrivateTag
      """
      #  QPlatformVideoDevices::PrivateTag::PrivateTag()
      self._noteCreation(
          QPlatformVideoDevices.PrivateTag, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN21QPlatformVideoDevices10PrivateTagC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPlatformVideoDevices.PrivateTag) -> None:
      """
      Notes what was given, for Qt's
      'QPlatformVideoDevices::PrivateTag::PrivateTag(const
      QPlatformVideoDevices::PrivateTag &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qplatformvideodevices-privatetag.html#PrivateTag

      Parameters
      ----------

      other : QPlatformVideoDevices.PrivateTag
        Passed on as a value: Qt reads the C++
        QPlatformVideoDevices::PrivateTag, which stays Python's own.
      """
      #  QPlatformVideoDevices::PrivateTag::PrivateTag(const
      #      QPlatformVideoDevices::PrivateTag &other)
      self._noteCreation(
          QPlatformVideoDevices.PrivateTag, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN21QPlatformVideoDevices10PrivateTagC1ERKS0_',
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
    Calls Qt's 'QString QPlatformVideoDevices::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformvideodevices.html#tr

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
    #  QString QPlatformVideoDevices::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN21QPlatformVideoDevices2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformVideoDevices'
  #  The signals Qt declares in QPlatformVideoDevices, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('videoInputsChanged',)

  #  What C++ makes a QPlatformVideoDevices of, unasked, where a
  #  QPlatformVideoDevices is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPlatformVideoDevices is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPlatformMediaIntegration',)

  #  A C++ QPlatformVideoDevices Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformVideoDevices'

  #  The functions Qt calls itself that QPlatformVideoDevices is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'findVideoInputs': (
          ('_ZNK21QPlatformVideoDevices15findVideoInputsEv',
           ('address', 'list', 'QList|QtMultimedia:QCameraDevice'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformVideoDevices, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_integration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_integration.GET
  def _getM_integration(self) -> Optional[QPlatformMediaIntegration]:
    """
    Reads Qt's data member 'QPlatformMediaIntegration *
    QPlatformVideoDevices::m_integration'.
    """
    #  reads the data member QPlatformMediaIntegration *
    #      QPlatformVideoDevices::m_integration
    address = self.uglySide.call(
        'ritual_get_21QPlatformVideoDevices13m_integration',
    )
    from . import QPlatformMediaIntegration
    return QPlatformMediaIntegration._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformVideoDevices::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformVideoDevices::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QPlatformVideoDevices10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def videoInputs(self) -> QList[QCameraDevice]:
    """
    Calls Qt's 'QList<QCameraDevice> QPlatformVideoDevices::videoInputs()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#videoInputs

    Returns
    -------

    QList[QCameraDevice]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCameraDevice> QPlatformVideoDevices::videoInputs() const
    address = self.uglySide.call(
        'ritual_ZNK21QPlatformVideoDevices11videoInputsEv',
    )
    from . import QCameraDevice
    return QList[QCameraDevice]._cuteOwning(address)

  @abstract
  def findVideoInputs(self) -> QList[QCameraDevice]:
    """
    Qt's 'QList<QCameraDevice> QPlatformVideoDevices::findVideoInputs()
    const', an abstract method: a class built on QPlatformVideoDevices writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#findVideoInputs

    Returns
    -------

    QList[QCameraDevice]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_integration.SET
  def _setM_integration(self, value: QPlatformMediaIntegration) -> None:
    """
    Writes Qt's data member 'QPlatformMediaIntegration *
    QPlatformVideoDevices::m_integration'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPlatformMediaIntegration
    if not isinstance(value, (QPlatformMediaIntegration, NoneType)):
      raise TypeException(
          'm_integration', value, QPlatformMediaIntegration, NoneType)
    #  writes the data member QPlatformMediaIntegration *
    #      QPlatformVideoDevices::m_integration
    self.uglySide.call(
        'ritual_set_21QPlatformVideoDevices13m_integration',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPlatformMediaIntegration)
  @overload(NoneType)
  def __init__(
      self,
      integration: Optional[QPlatformMediaIntegration],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformVideoDevices::QPlatformVideoDevices(QPlatformMediaIntegration
    *integration)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#QPlatformVideoDevices

    Parameters
    ----------

    integration : Optional[QPlatformMediaIntegration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPlatformVideoDevices::QPlatformVideoDevices(QPlatformMediaIntegration
    #      *integration)
    self._noteCreation(QPlatformVideoDevices, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN21QPlatformVideoDevicesC1EP25QPlatformMediaIntegration',
        self._addressOf(integration),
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

  def onVideoInputsChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformVideoDevices::onVideoInputsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#onVideoInputsChanged
    """
    #  void QPlatformVideoDevices::onVideoInputsChanged()
    self.uglySide.call(
        'ritual_ZN21QPlatformVideoDevices20onVideoInputsChangedEv',
    )

  def updateVideoInputsCache(self) -> None:
    """
    Calls Qt's 'void QPlatformVideoDevices::updateVideoInputsCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#updateVideoInputsCache
    """
    #  void QPlatformVideoDevices::updateVideoInputsCache()
    self.uglySide.call(
        'ritual_ZN21QPlatformVideoDevices22updateVideoInputsCacheEv',
    )

  @overload(PrivateTag)
  def videoInputsChanged(self, a0: PrivateTag) -> None:
    """
    Calls Qt's 'void QPlatformVideoDevices::videoInputsChanged(PrivateTag
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvideodevices.html#videoInputsChanged

    Parameters
    ----------

    a0 : PrivateTag
      Passed on as a value: Qt reads the C++
      QPlatformVideoDevices::PrivateTag, which stays Python's own.
    """
    #  void QPlatformVideoDevices::videoInputsChanged(PrivateTag a0)
    self.uglySide.call(
        'ritual_ZN21QPlatformVideoDevices18videoInputsChangedENS_10PrivateT'
        'agE',
        self._valueOf(a0),
    )
