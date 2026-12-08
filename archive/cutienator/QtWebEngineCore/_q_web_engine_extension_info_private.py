"""
QWebEngineExtensionInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebengineextensioninfo_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineExtensionInfoPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineExtensionInfoPrivate(QSharedData):
  """
  The cute side of Qt's QWebEngineExtensionInfoPrivate: a plain Python object
  standing in front of one C++ QWebEngineExtensionInfoPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QWebEngineExtensionInfoPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QWebEngineExtensionInfoPrivate around as a copy, so every C++
  QWebEngineExtensionInfoPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QWebEngineExtensionInfoPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'name', 'description', 'path',
  'error', 'actionPopupUrl'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QWebEngineExtensionInfoPrivate that
  Python can read are attributes, 2 in all: 'm_data', 'm_manager'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineExtensionInfoPrivate::~QWebEngineExtensionInfoPrivate()':
    the destructor: Python removes its C++ QWebEngineExtensionInfoPrivate by
    it, and has no other use for it.
  - Qt's 'std::string QWebEngineExtensionInfoPrivate::id() const': gives a
    type Python has no way to take yet.
  - Qt's 'writes the data member QtWebEngineCore::ExtensionManager *
    QWebEngineExtensionInfoPrivate::m_manager': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QWebEngineExtensionInfoPrivate is created at the first use, not
    by 'QWebEngineExtensionInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineExtensionInfoPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineExtensionInfoPrivate.
  - Each name of Qt's QWebEngineExtensionInfoPrivate that has no cute
    function yet, 'id', 'isEnabled', 'isInstalled', 'isLoaded', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QWebEngineExtensionInfoPrivate, each a
  #  class in here as in C++.

  class ExtensionData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWebEngineExtensionInfoPrivate::ExtensionData: a
    plain Python object standing in front of one C++
    QWebEngineExtensionInfoPrivate::ExtensionData.

    C++ hands a QWebEngineExtensionInfoPrivate::ExtensionData around as a
    copy, so every C++ QWebEngineExtensionInfoPrivate::ExtensionData behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWebEngineExtensionInfoPrivate::ExtensionData yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QWebEngineExtensionInfoPrivate::ExtensionData that Python can read
    are attributes, 5 in all: 'name', 'description', 'path', 'error',
    'actionPopupUrl'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWebEngineExtensionInfoPrivate::ExtensionData::~ExtensionData()':
      the destructor: Python removes its C++
      QWebEngineExtensionInfoPrivate::ExtensionData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QWebEngineExtensionInfoPrivate::ExtensionData is created at the
      first use, not by 'QWebEngineExtensionInfoPrivate::ExtensionData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWebEngineExtensionInfoPrivate::ExtensionData back
      gives a copy the ritual made for Python, in a new cute
      QWebEngineExtensionInfoPrivate::ExtensionData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWebEngineExtensionInfoPrivate::ExtensionData'

    #  Qt's '~QWebEngineExtensionInfoPrivate::ExtensionData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWebEngineExtensionInfoPrivate::ExtensionData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWebEngineExtensionInfoPrivate::ExtensionData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    description = Field()
    path = Field()
    error = Field()
    actionPopupUrl = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::name'.
      """
      #  reads the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::name
      return self.uglySide.call(
          'ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData4name',
      )

    @description.GET
    def _getDescription(self) -> str:
      """
      Reads Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::description'.
      """
      #  reads the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::description
      return self.uglySide.call(
          'ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData11desc'
          'ription',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::path'.
      """
      #  reads the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::path
      return self.uglySide.call(
          'ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData4path',
      )

    @error.GET
    def _getError(self) -> str:
      """
      Reads Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::error'.
      """
      #  reads the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::error
      return self.uglySide.call(
          'ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData5error',
      )

    @actionPopupUrl.GET
    def _getActionPopupUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QWebEngineExtensionInfoPrivate::ExtensionData.
      It keeps this object alive while it is held.
      """
      #  reads the data member QUrl
      #      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl
      address = self.uglySide.call(
          'ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData14acti'
          'onPopupUrl',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::name
      self.uglySide.call(
          'ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData4name',
          value,
      )

    @description.SET
    def _setDescription(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::description'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('description', value, str)
      #  writes the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::description
      self.uglySide.call(
          'ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData11desc'
          'ription',
          value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::path'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::path
      self.uglySide.call(
          'ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData4path',
          value,
      )

    @error.SET
    def _setError(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWebEngineExtensionInfoPrivate::ExtensionData::error'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('error', value, str)
      #  writes the data member QString
      #      QWebEngineExtensionInfoPrivate::ExtensionData::error
      self.uglySide.call(
          'ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData5error',
          value,
      )

    @actionPopupUrl.SET
    def _setActionPopupUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('actionPopupUrl', value, QUrl)
      #  writes the data member QUrl
      #      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl
      self.uglySide.call(
          'ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData14acti'
          'onPopupUrl',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtensionData:
      """
      Gives a new QWebEngineExtensionInfoPrivate::ExtensionData made by Qt's
      copy constructor: a C++ QWebEngineExtensionInfoPrivate::ExtensionData
      of its own, which Python owns, holding what this one holds.
      """
      return QWebEngineExtensionInfoPrivate.ExtensionData(self)

    def __deepcopy__(self, memo: dict) -> ExtensionData:
      """As '__copy__': C++ copies a QWebEngineExtensionInfoPrivate::ExtensionData whole."""
      return QWebEngineExtensionInfoPrivate.ExtensionData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebengineextensioninfoprivate-extensiondata.html
      """
      #  QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData()
      self._noteCreation(
          QWebEngineExtensionInfoPrivate.ExtensionData,
          lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWebEngineExtensionInfoPrivate.ExtensionData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData(const
      QWebEngineExtensionInfoPrivate::ExtensionData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebengineextensioninfoprivate-extensiondata.html

      Parameters
      ----------

      other : QWebEngineExtensionInfoPrivate.ExtensionData
        Passed on as a value: Qt reads the C++
        QWebEngineExtensionInfoPrivate::ExtensionData, which stays Python's
        own.
      """
      #  QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData(const
      #      QWebEngineExtensionInfoPrivate::ExtensionData &other)
      self._noteCreation(
          QWebEngineExtensionInfoPrivate.ExtensionData,
          lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataC1ER'
              'KS0_',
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
  __qt_class__ = 'QWebEngineExtensionInfoPrivate'

  #  Qt's '~QWebEngineExtensionInfoPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineExtensionInfoPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QWebEngineExtensionInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineExtensionInfoPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> ExtensionData:
    """
    Reads Qt's data member 'QWebEngineExtensionInfoPrivate::ExtensionData
    QWebEngineExtensionInfoPrivate::m_data' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWebEngineExtensionInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member ExtensionData
    #      QWebEngineExtensionInfoPrivate::m_data
    address = self.uglySide.call(
        'ritual_get_30QWebEngineExtensionInfoPrivate6m_data',
    )
    return QWebEngineExtensionInfoPrivate.ExtensionData._cuteInside(address, self)

  @m_manager.GET
  def _getM_manager(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::ExtensionManager *
    QWebEngineExtensionInfoPrivate::m_manager'.
    """
    #  reads the data member QtWebEngineCore::ExtensionManager *
    #      QWebEngineExtensionInfoPrivate::m_manager
    return self.uglySide.call(
        'ritual_get_30QWebEngineExtensionInfoPrivate9m_manager',
    )

  def name(self) -> str:
    """
    Calls Qt's 'QString QWebEngineExtensionInfoPrivate::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineExtensionInfoPrivate::name() const
    return self.uglySide.call(
        'ritual_ZNK30QWebEngineExtensionInfoPrivate4nameEv',
    )

  def description(self) -> str:
    """
    Calls Qt's 'QString QWebEngineExtensionInfoPrivate::description() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html#description

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineExtensionInfoPrivate::description() const
    return self.uglySide.call(
        'ritual_ZNK30QWebEngineExtensionInfoPrivate11descriptionEv',
    )

  def path(self) -> str:
    """
    Calls Qt's 'QString QWebEngineExtensionInfoPrivate::path() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineExtensionInfoPrivate::path() const
    return self.uglySide.call(
        'ritual_ZNK30QWebEngineExtensionInfoPrivate4pathEv',
    )

  def error(self) -> str:
    """
    Calls Qt's 'QString QWebEngineExtensionInfoPrivate::error() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html#error

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineExtensionInfoPrivate::error() const
    return self.uglySide.call(
        'ritual_ZNK30QWebEngineExtensionInfoPrivate5errorEv',
    )

  def actionPopupUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineExtensionInfoPrivate::actionPopupUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html#actionPopupUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineExtensionInfoPrivate::actionPopupUrl() const
    address = self.uglySide.call(
        'ritual_ZNK30QWebEngineExtensionInfoPrivate14actionPopupUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: ExtensionData) -> None:
    """
    Writes Qt's data member 'QWebEngineExtensionInfoPrivate::ExtensionData
    QWebEngineExtensionInfoPrivate::m_data'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineExtensionInfoPrivate.ExtensionData):
      raise TypeException(
          'm_data', value, QWebEngineExtensionInfoPrivate.ExtensionData)
    #  writes the data member ExtensionData
    #      QWebEngineExtensionInfoPrivate::m_data
    self.uglySide.call(
        'ritual_set_30QWebEngineExtensionInfoPrivate6m_data',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineExtensionInfoPrivate:
    """
    Gives a new QWebEngineExtensionInfoPrivate made by Qt's copy constructor:
    a C++ QWebEngineExtensionInfoPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QWebEngineExtensionInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineExtensionInfoPrivate:
    """As '__copy__': C++ copies a QWebEngineExtensionInfoPrivate whole."""
    return QWebEngineExtensionInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QWebEngineExtensionInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
    QWebEngineExtensionInfoPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html

    Parameters
    ----------

    other : QWebEngineExtensionInfoPrivate
      Passed on as a value: Qt reads the C++ QWebEngineExtensionInfoPrivate,
      which stays Python's own.
    """
    #  QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
    #      QWebEngineExtensionInfoPrivate &other)
    self._noteCreation(
        QWebEngineExtensionInfoPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN30QWebEngineExtensionInfoPrivateC1ERKS_',
            self._valueOf(other),
        ))

  @overload(ExtensionData, int)
  @overload(ExtensionData, NoneType)
  def __init__(self, data: ExtensionData, manager: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
    ExtensionData &data, QtWebEngineCore::ExtensionManager *manager)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineextensioninfoprivate.html

    Parameters
    ----------

    data : ExtensionData
      Passed on as a value: Qt reads the C++
      QWebEngineExtensionInfoPrivate::ExtensionData, which stays Python's
      own.

    manager : Optional[int]
      The address of a 'QtWebEngineCore::ExtensionManager', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
    #      ExtensionData &data, QtWebEngineCore::ExtensionManager *manager)
    self._noteCreation(
        QWebEngineExtensionInfoPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN30QWebEngineExtensionInfoPrivateC1ERKNS_13ExtensionDa'
            'taEPN15QtWebEngineCore16ExtensionManagerE',
            self._valueOf(data), manager,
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

  @staticmethod
  def id(*__, **_) -> Never:
    """
    Qt's 'std::string QWebEngineExtensionInfoPrivate::id() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QWebEngineExtensionInfoPrivate.id' has no cute function yet. Qt's "
        "'std::string QWebEngineExtensionInfoPrivate::id() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def isEnabled(*__, **_) -> Never:
    """
    Qt's 'bool QWebEngineExtensionInfoPrivate::isEnabled() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QtWebEngineCore::ExtensionManager'.
    """
    raise NotImplementedError(
        "'QWebEngineExtensionInfoPrivate.isEnabled' has no cute function "
        "yet. Qt's 'bool QWebEngineExtensionInfoPrivate::isEnabled() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QtWebEngineCore::ExtensionManager'.")

  @staticmethod
  def isInstalled(*__, **_) -> Never:
    """
    Qt's 'bool QWebEngineExtensionInfoPrivate::isInstalled() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QtWebEngineCore::ExtensionManager'.
    """
    raise NotImplementedError(
        "'QWebEngineExtensionInfoPrivate.isInstalled' has no cute function "
        "yet. Qt's 'bool QWebEngineExtensionInfoPrivate::isInstalled() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QtWebEngineCore::ExtensionManager'.")

  @staticmethod
  def isLoaded(*__, **_) -> Never:
    """
    Qt's 'bool QWebEngineExtensionInfoPrivate::isLoaded() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QtWebEngineCore::ExtensionManager'.
    """
    raise NotImplementedError(
        "'QWebEngineExtensionInfoPrivate.isLoaded' has no cute function "
        "yet. Qt's 'bool QWebEngineExtensionInfoPrivate::isLoaded() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QtWebEngineCore::ExtensionManager'.")
