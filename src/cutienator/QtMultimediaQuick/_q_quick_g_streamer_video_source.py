"""
QQuickGStreamerVideoSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qquickgstreamervideosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickGStreamerVideoSource to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QObject
from ..QtMultimedia import QGStreamerVideoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGStreamerVideoSource(QGStreamerVideoSource):
  """
  The cute side of Qt's QQuickGStreamerVideoSource: a plain Python object
  standing in front of one C++ QQuickGStreamerVideoSource.

  It is built on the cute 'QGStreamerVideoSource', as Qt's
  QQuickGStreamerVideoSource is built on Qt's QGStreamerVideoSource, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGStreamerVideoSource that has a ritual and
  that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'qmlIsActive', 'qmlSetActive', 'setQmlGstBinDescription'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickGStreamerVideoSource that Python can read are attributes, 1 in all:
  'm_pendingProperties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGStreamerVideoSource::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickGStreamerVideoSource::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member std::optional<PendingProperties>
    QQuickGStreamerVideoSource::m_pendingProperties': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickGStreamerVideoSource is created at the first use, not by
    'QQuickGStreamerVideoSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGStreamerVideoSource.
  - Qt tells when it has removed the C++ QQuickGStreamerVideoSource. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QQuickGStreamerVideoSource, each a class in
  #  here as in C++.

  class PendingProperties(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGStreamerVideoSource::PendingProperties: a
    plain Python object standing in front of one C++
    QQuickGStreamerVideoSource::PendingProperties.

    C++ hands a QQuickGStreamerVideoSource::PendingProperties around as a
    copy, so every C++ QQuickGStreamerVideoSource::PendingProperties behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGStreamerVideoSource::PendingProperties yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickGStreamerVideoSource::PendingProperties that Python can read
    are attributes, 1 in all: 'active'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuickGStreamerVideoSource::PendingProperties::~PendingProperties()':
      the destructor: Python removes its C++
      QQuickGStreamerVideoSource::PendingProperties by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQuickGStreamerVideoSource::PendingProperties is created at the
      first use, not by 'QQuickGStreamerVideoSource::PendingProperties(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGStreamerVideoSource::PendingProperties back
      gives a copy the ritual made for Python, in a new cute
      QQuickGStreamerVideoSource::PendingProperties.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGStreamerVideoSource::PendingProperties'

    #  Qt's '~QQuickGStreamerVideoSource::PendingProperties()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuickGStreamerVideoSource::PendingProperties behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN26QQuickGStreamerVideoSource17PendingPropertiesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickGStreamerVideoSource::PendingProperties, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    active = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @active.GET
    def _getActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGStreamerVideoSource::PendingProperties::active'.
      """
      #  reads the data member bool
      #      QQuickGStreamerVideoSource::PendingProperties::active
      return self.uglySide.call(
          'ritual_get_26QQuickGStreamerVideoSource17PendingProperties6activ'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @active.SET
    def _setActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGStreamerVideoSource::PendingProperties::active'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('active', value, bool)
      #  writes the data member bool
      #      QQuickGStreamerVideoSource::PendingProperties::active
      self.uglySide.call(
          'ritual_set_26QQuickGStreamerVideoSource17PendingProperties6activ'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PendingProperties:
      """
      Gives a new QQuickGStreamerVideoSource::PendingProperties made by Qt's
      copy constructor: a C++ QQuickGStreamerVideoSource::PendingProperties
      of its own, which Python owns, holding what this one holds.
      """
      return QQuickGStreamerVideoSource.PendingProperties(self)

    def __deepcopy__(self, memo: dict) -> PendingProperties:
      """As '__copy__': C++ copies a QQuickGStreamerVideoSource::PendingProperties whole."""
      return QQuickGStreamerVideoSource.PendingProperties(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGStreamerVideoSource::PendingProperties::PendingProperties()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgstreamervideosource-pendingproperties.html
      """
      #  QQuickGStreamerVideoSource::PendingProperties::PendingProperties()
      self._noteCreation(
          QQuickGStreamerVideoSource.PendingProperties,
          lambda: Rituals.callFrom(
              'QtMultimediaQuick',
              'ritual_ZN26QQuickGStreamerVideoSource17PendingPropertiesC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGStreamerVideoSource.PendingProperties,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGStreamerVideoSource::PendingProperties::PendingProperties(const
      QQuickGStreamerVideoSource::PendingProperties &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgstreamervideosource-pendingproperties.html

      Parameters
      ----------

      other : QQuickGStreamerVideoSource.PendingProperties
        Passed on as a value: Qt reads the C++
        QQuickGStreamerVideoSource::PendingProperties, which stays Python's
        own.
      """
      #  QQuickGStreamerVideoSource::PendingProperties::
      #      PendingProperties(const
      #      QQuickGStreamerVideoSource::PendingProperties &other)
      self._noteCreation(
          QQuickGStreamerVideoSource.PendingProperties,
          lambda: Rituals.callFrom(
              'QtMultimediaQuick',
              'ritual_ZN26QQuickGStreamerVideoSource17PendingPropertiesC1ER'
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
    Calls Qt's 'QString QQuickGStreamerVideoSource::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgstreamervideosource.html#tr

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
    #  QString QQuickGStreamerVideoSource::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN26QQuickGStreamerVideoSource2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGStreamerVideoSource'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGStreamerVideoSource, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_pendingProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pendingProperties.GET
  def _getM_pendingProperties(self) -> Optional[PendingProperties]:
    """
    Reads Qt's data member
    'std::optional<QQuickGStreamerVideoSource::PendingProperties>
    QQuickGStreamerVideoSource::m_pendingProperties'.
    """
    #  reads the data member std::optional<PendingProperties>
    #      QQuickGStreamerVideoSource::m_pendingProperties
    address = self.uglySide.call(
        'ritual_get_26QQuickGStreamerVideoSource19m_pendingProperties',
    )
    if address is None:
      return None
    return QQuickGStreamerVideoSource.PendingProperties._cuteOwning(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGStreamerVideoSource::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgstreamervideosource.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGStreamerVideoSource::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickGStreamerVideoSource10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def qmlIsActive(self) -> bool:
    """
    Calls Qt's 'bool QQuickGStreamerVideoSource::qmlIsActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgstreamervideosource.html#qmlIsActive
    """
    #  bool QQuickGStreamerVideoSource::qmlIsActive() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickGStreamerVideoSource11qmlIsActiveEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setQmlGstBinDescription(self, gstBinDescription: str) -> None:
    """
    Calls Qt's 'void
    QQuickGStreamerVideoSource::setQmlGstBinDescription(QString
    gstBinDescription)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgstreamervideosource.html

    Parameters
    ----------

    gstBinDescription : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGStreamerVideoSource::setQmlGstBinDescription(QString
    #      gstBinDescription)
    self.uglySide.call(
        'ritual_ZN26QQuickGStreamerVideoSource23setQmlGstBinDescriptionE7QS'
        'tring',
        gstBinDescription,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGStreamerVideoSource::QQuickGStreamerVideoSource(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgstreamervideosource.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGStreamerVideoSource::QQuickGStreamerVideoSource(QObject
    #      *parent)
    self._noteCreation(QQuickGStreamerVideoSource, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN26QQuickGStreamerVideoSourceC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(bool)
  def qmlSetActive(self, active: bool) -> None:
    """
    Calls Qt's 'void QQuickGStreamerVideoSource::qmlSetActive(bool active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgstreamervideosource.html#qmlSetActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QQuickGStreamerVideoSource::qmlSetActive(bool active)
    self.uglySide.call(
        'ritual_ZN26QQuickGStreamerVideoSource12qmlSetActiveEb', active,
    )
