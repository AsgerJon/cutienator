"""
qdesigner_internal::QDesignerFormBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_formbuilder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::QDesignerFormBuilder to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QFormBuilder, qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QString
  from ..QtGui import QIcon, QPixmap
  from ..QtWidgets import QLayout, QLayoutItem, QWidget
  from . import DomLayout, DomLayoutItem, DomProperty, DomResources, DomUI
  from . import DomWidget, QDesignerFormEditorInterface
  from . import QDesignerFormWindowInterface, QtResourceSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomLayout = WAIT['DomLayout']
  DomLayoutItem = WAIT['DomLayoutItem']
  DomProperty = WAIT['DomProperty']
  DomResources = WAIT['DomResources']
  DomUI = WAIT['DomUI']
  DomWidget = WAIT['DomWidget']
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QLayout = WAIT['QLayout']
  QLayoutItem = WAIT['QLayoutItem']
  QObject = WAIT['QObject']
  QString = WAIT['QString']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerFormBuilder(QFormBuilder):
  """
  The cute side of Qt's qdesigner_internal::QDesignerFormBuilder: a plain
  Python object standing in front of one C++
  qdesigner_internal::QDesignerFormBuilder.

  It is built on the cute 'QFormBuilder', as Qt's
  qdesigner_internal::QDesignerFormBuilder is built on Qt's QFormBuilder, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::QDesignerFormBuilder that has a
  ritual and that Python can call so far, 15 names in all: 'createWidget',
  'core', 'systemStyle', 'createPreview', 'createPreviewPixmap', 'create',
  'createDom', 'createResources', 'addItem', 'nameToIcon', 'nameToPixmap',
  'applyProperties', 'loadExtraInfo', 'internalResourceSet', 'deviceProfile'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's qdesigner_internal::QDesignerFormBuilder that Python can read are
  attributes, 6 in all: 'm_core', 'm_customWidgetsWithScript',
  'm_deviceProfile', 'm_ignoreCreateResources', 'm_tempResourceSet',
  'm_mainWidget'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ qdesigner_internal::QDesignerFormBuilder is created at the first
    use, not by 'qdesigner_internal::QDesignerFormBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::QDesignerFormBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QDesignerFormWindowInterface, str, str,
      WAIT['qdesigner_internal.DeviceProfile'], QString,
  )
  @overload(
      QDesignerFormWindowInterface, str, str,
      WAIT['qdesigner_internal.DeviceProfile'], NoneType,
  )
  @overload(
      NoneType, str, str, WAIT['qdesigner_internal.DeviceProfile'], QString,
  )
  @overload(
      NoneType, str, str, WAIT['qdesigner_internal.DeviceProfile'], NoneType,
  )
  def createPreview(
      fw: Optional[QDesignerFormWindowInterface],
      styleName: str,
      appStyleSheet: str,
      deviceProfile: qdesigner_internal.DeviceProfile,
      errorMessage: Optional[QString],
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    QDesignerFormWindowInterface *fw, const QString &styleName, const QString
    &appStyleSheet, const DeviceProfile &deviceProfile, QString
    *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleName : str
      Passed on as it is: a QString is made of it for the call.

    appStyleSheet : str
      Passed on as it is: a QString is made of it for the call.

    deviceProfile : qdesigner_internal.DeviceProfile
      Passed on as a value: Qt reads the C++
      qdesigner_internal::DeviceProfile, which stays Python's own.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    #      QDesignerFormWindowInterface *fw, const QString &styleName, const
    #      QString &appStyleSheet, const DeviceProfile &deviceProfile,
    #      QString *errorMessage)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder13createPreview'
        'EPK28QDesignerFormWindowInterfaceRK7QStringS6_RKNS_13DeviceProfile'
        'EPS4_', CuteMixin._addressOf(fw), styleName, appStyleSheet,
        CuteMixin._valueOf(deviceProfile),
        CuteMixin._addressOf(errorMessage))
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @staticmethod
  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  @overload(QDesignerFormWindowInterface, str)
  @overload(NoneType, str)
  def createPreview(
      fw: Optional[QDesignerFormWindowInterface],
      styleName: str = '',
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    QDesignerFormWindowInterface *fw, const QString &styleName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    #      QDesignerFormWindowInterface *fw, const QString &styleName)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder13createPreview'
        'EPK28QDesignerFormWindowInterfaceRK7QString',
        CuteMixin._addressOf(fw), styleName)
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @staticmethod
  @overload(QDesignerFormWindowInterface, str, str, QString)
  @overload(QDesignerFormWindowInterface, str, str, NoneType)
  @overload(NoneType, str, str, QString)
  @overload(NoneType, str, str, NoneType)
  def createPreview(
      fw: Optional[QDesignerFormWindowInterface],
      styleName: str,
      appStyleSheet: str,
      errorMessage: Optional[QString],
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    QDesignerFormWindowInterface *fw, const QString &styleName, const QString
    &appStyleSheet, QString *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleName : str
      Passed on as it is: a QString is made of it for the call.

    appStyleSheet : str
      Passed on as it is: a QString is made of it for the call.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    #      QDesignerFormWindowInterface *fw, const QString &styleName, const
    #      QString &appStyleSheet, QString *errorMessage)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder13createPreview'
        'EPK28QDesignerFormWindowInterfaceRK7QStringS6_PS4_',
        CuteMixin._addressOf(fw), styleName, appStyleSheet,
        CuteMixin._addressOf(errorMessage))
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @staticmethod
  @overload(QDesignerFormWindowInterface, str, str)
  @overload(NoneType, str, str)
  def createPreview(
      fw: Optional[QDesignerFormWindowInterface],
      styleName: str,
      appStyleSheet: str,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    QDesignerFormWindowInterface *fw, const QString &styleName, const QString
    &appStyleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleName : str
      Passed on as it is: a QString is made of it for the call.

    appStyleSheet : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::createPreview(const
    #      QDesignerFormWindowInterface *fw, const QString &styleName, const
    #      QString &appStyleSheet)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder13createPreview'
        'EPK28QDesignerFormWindowInterfaceRK7QStringS6_',
        CuteMixin._addressOf(fw), styleName, appStyleSheet)
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @staticmethod
  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  @overload(QDesignerFormWindowInterface, str)
  @overload(NoneType, str)
  @overload(QDesignerFormWindowInterface, str, str)
  @overload(NoneType, str, str)
  def createPreviewPixmap(
      fw: Optional[QDesignerFormWindowInterface],
      styleName: str = '',
      appStyleSheet: str = '',
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap
    qdesigner_internal::QDesignerFormBuilder::createPreviewPixmap(const
    QDesignerFormWindowInterface *fw, const QString &styleName, const QString
    &appStyleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    appStyleSheet : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap qdesigner_internal::QDesignerFormBuilder::createPreviewPixmap(
    #      const QDesignerFormWindowInterface *fw, const QString &styleName,
    #      const QString &appStyleSheet)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder19createPreview'
        'PixmapEPK28QDesignerFormWindowInterfaceRK7QStringS6_',
        CuteMixin._addressOf(fw), styleName, appStyleSheet)
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::QDesignerFormBuilder'

  #  What C++ makes a qdesigner_internal::QDesignerFormBuilder of, unasked,
  #  where a qdesigner_internal::QDesignerFormBuilder is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a qdesigner_internal::QDesignerFormBuilder is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDesignerFormEditorInterface',)

  #  The functions Qt calls itself that
  #  qdesigner_internal::QDesignerFormBuilder is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'createWidget': (
          ('_ZN18qdesigner_internal20QDesignerFormBuilder12createWidgetEP9D'
           'omWidgetP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtDesigner:DomWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'nameToIcon': (
          ('_ZN18qdesigner_internal20QDesignerFormBuilder10nameToIconERK7QS'
           'tringS3_',
           ('address', 'value', 'QtGui:QIcon'),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'nameToPixmap': (
          ('_ZN18qdesigner_internal20QDesignerFormBuilder12nameToPixmapERK7'
           'QStringS3_',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::QDesignerFormBuilder, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_core = Field()
  m_customWidgetsWithScript = Field()
  m_deviceProfile = Field()
  m_ignoreCreateResources = Field()
  m_tempResourceSet = Field()
  m_mainWidget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::QDesignerFormBuilder::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::QDesignerFormBuilder::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @m_customWidgetsWithScript.GET
  def _getM_customWidgetsWithScript(self) -> QSet[QWidget]:
    """
    Reads Qt's data member
    'qdesigner_internal::QDesignerFormBuilder::WidgetSet
    qdesigner_internal::QDesignerFormBuilder::m_customWidgetsWithScript' in
    place: what it gives stands for the member itself, and a change made
    through it changes this qdesigner_internal::QDesignerFormBuilder. It
    keeps this object alive while it is held.
    """
    #  reads the data member WidgetSet
    #      qdesigner_internal::QDesignerFormBuilder::
    #      m_customWidgetsWithScript
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder25m_customWid'
        'getsWithScript',
    )
    from ..QtWidgets import QWidget
    return QSet[QWidget]._cuteInside(address, self)

  @m_deviceProfile.GET
  def _getM_deviceProfile(self) -> qdesigner_internal.DeviceProfile:
    """
    Reads Qt's data member 'qdesigner_internal::DeviceProfile
    qdesigner_internal::QDesignerFormBuilder::m_deviceProfile'.
    """
    #  reads the data member const DeviceProfile
    #      qdesigner_internal::QDesignerFormBuilder::m_deviceProfile
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder15m_devicePro'
        'file',
    )
    return qdesigner_internal.DeviceProfile._cuteOwning(address)

  @m_ignoreCreateResources.GET
  def _getM_ignoreCreateResources(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::QDesignerFormBuilder::m_ignoreCreateResources'.
    """
    #  reads the data member bool
    #      qdesigner_internal::QDesignerFormBuilder::m_ignoreCreateResources
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder23m_ignoreCre'
        'ateResources',
    )

  @m_tempResourceSet.GET
  def _getM_tempResourceSet(self) -> Optional[QtResourceSet]:
    """
    Reads Qt's data member 'QtResourceSet *
    qdesigner_internal::QDesignerFormBuilder::m_tempResourceSet'.
    """
    #  reads the data member QtResourceSet *
    #      qdesigner_internal::QDesignerFormBuilder::m_tempResourceSet
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder17m_tempResou'
        'rceSet',
    )
    from . import QtResourceSet
    return QtResourceSet._cuteAt(address)

  @m_mainWidget.GET
  def _getM_mainWidget(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::QDesignerFormBuilder::m_mainWidget'.
    """
    #  reads the data member bool
    #      qdesigner_internal::QDesignerFormBuilder::m_mainWidget
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal20QDesignerFormBuilder12m_mainWidge'
        't',
    )

  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Calls Qt's 'QDesignerFormEditorInterface
    *qdesigner_internal::QDesignerFormBuilder::core() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormEditorInterface
    #      *qdesigner_internal::QDesignerFormBuilder::core() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20QDesignerFormBuilder4coreEv',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  def systemStyle(self) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::QDesignerFormBuilder::systemStyle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::QDesignerFormBuilder::systemStyle() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20QDesignerFormBuilder11systemStyleE'
        'v',
    )

  def internalResourceSet(self) -> Optional[QtResourceSet]:
    """
    Calls Qt's 'QtResourceSet
    *qdesigner_internal::QDesignerFormBuilder::internalResourceSet() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Returns
    -------

    Optional[QtResourceSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtResourceSet
    #      *qdesigner_internal::QDesignerFormBuilder::internalResourceSet()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20QDesignerFormBuilder19internalReso'
        'urceSetEv',
    )
    from . import QtResourceSet
    return QtResourceSet._cuteAt(address)

  def deviceProfile(self) -> qdesigner_internal.DeviceProfile:
    """
    Calls Qt's 'DeviceProfile
    qdesigner_internal::QDesignerFormBuilder::deviceProfile() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Returns
    -------

    qdesigner_internal.DeviceProfile
      A new cute qdesigner_internal::DeviceProfile around the copy Qt gave
      back. Python owns it.
    """
    #  DeviceProfile
    #      qdesigner_internal::QDesignerFormBuilder::deviceProfile() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20QDesignerFormBuilder13deviceProfil'
        'eEv',
    )
    return qdesigner_internal.DeviceProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::QDesignerFormBuilder::m_core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::QDesignerFormBuilder::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20QDesignerFormBuilder6m_core',
        self._addressOf(value),
    )

  @m_customWidgetsWithScript.SET
  def _setM_customWidgetsWithScript(self, value: QSet[QWidget]) -> None:
    """
    Writes Qt's data member
    'qdesigner_internal::QDesignerFormBuilder::WidgetSet
    qdesigner_internal::QDesignerFormBuilder::m_customWidgetsWithScript'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QSet[QWidget](value)
    if not isinstance(value, QSet[QWidget]):
      raise TypeException('m_customWidgetsWithScript', value, QSet[QWidget])
    #  writes the data member WidgetSet
    #      qdesigner_internal::QDesignerFormBuilder::
    #      m_customWidgetsWithScript
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20QDesignerFormBuilder25m_customWid'
        'getsWithScript',
        self._valueOf(value),
    )

  @m_ignoreCreateResources.SET
  def _setM_ignoreCreateResources(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::QDesignerFormBuilder::m_ignoreCreateResources'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ignoreCreateResources', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::QDesignerFormBuilder::m_ignoreCreateResources
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20QDesignerFormBuilder23m_ignoreCre'
        'ateResources',
        value,
    )

  @m_tempResourceSet.SET
  def _setM_tempResourceSet(self, value: QtResourceSet) -> None:
    """
    Writes Qt's data member 'QtResourceSet *
    qdesigner_internal::QDesignerFormBuilder::m_tempResourceSet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QtResourceSet
    if not isinstance(value, (QtResourceSet, NoneType)):
      raise TypeException(
          'm_tempResourceSet', value, QtResourceSet, NoneType)
    #  writes the data member QtResourceSet *
    #      qdesigner_internal::QDesignerFormBuilder::m_tempResourceSet
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20QDesignerFormBuilder17m_tempResou'
        'rceSet',
        self._addressOf(value),
    )

  @m_mainWidget.SET
  def _setM_mainWidget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::QDesignerFormBuilder::m_mainWidget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mainWidget', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::QDesignerFormBuilder::m_mainWidget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20QDesignerFormBuilder12m_mainWidge'
        't',
        value,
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

  @overload(QDesignerFormEditorInterface)
  @overload(NoneType)
  @overload(
      QDesignerFormEditorInterface, WAIT['qdesigner_internal.DeviceProfile'],
  )
  @overload(NoneType, WAIT['qdesigner_internal.DeviceProfile'])
  def __init__(
      self,
      core: Optional[QDesignerFormEditorInterface],
      deviceProfile: Optional[qdesigner_internal.DeviceProfile] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::QDesignerFormBuilder::QDesignerFormBuilder(
    QDesignerFormEditorInterface *core, const DeviceProfile &deviceProfile)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deviceProfile : Optional[qdesigner_internal.DeviceProfile]
      Passed on as a value: Qt reads the C++
      qdesigner_internal::DeviceProfile, which stays Python's own. May be
      left out, as in Qt: a new 'qdesigner_internal.DeviceProfile()' is then
      passed on.
    """
    #  qdesigner_internal::QDesignerFormBuilder::QDesignerFormBuilder(
    #      QDesignerFormEditorInterface *core, const DeviceProfile
    #      &deviceProfile)
    if deviceProfile is None:
      deviceProfile = qdesigner_internal.DeviceProfile()
    self._noteCreation(QDesignerFormBuilder, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilderC1EP28QDesigner'
        'FormEditorInterfaceRKNS_13DeviceProfileE', self._addressOf(core),
        self._valueOf(deviceProfile)))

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

  @overload(DomWidget)
  @overload(NoneType)
  @overload(DomWidget, QWidget)
  @overload(DomWidget, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def createWidget(
      self,
      ui_widget: Optional[DomWidget],
      parentWidget: Optional[QWidget] = None,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createWidget(DomWidget
    *ui_widget, QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget
    #      *qdesigner_internal::QDesignerFormBuilder::createWidget(DomWidget
    #      *ui_widget, QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder12createWidgetE'
        'P9DomWidgetP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder12createW'
          'idgetEP9DomWidgetP7QWidget')
    address = self.uglySide.call(
        ritual, self._addressOf(ui_widget), self._addressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(str, QWidget, str)
  @overload(str, NoneType, str)
  def createWidget(
      self,
      widgetName: str,
      parentWidget: Optional[QWidget],
      name: str,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::createWidget(const QString
    &widgetName, QWidget *parentWidget, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    widgetName : str
      Passed on as it is: a QString is made of it for the call.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::createWidget(const
    #      QString &widgetName, QWidget *parentWidget, const QString &name)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder12createWidgetE'
        'RK7QStringP7QWidgetS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder12createW'
          'idgetERK7QStringP7QWidgetS3_')
    address = self.uglySide.call(
        ritual, widgetName, self._addressOf(parentWidget), name,
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomUI, QWidget)
  @overload(DomUI, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def create(
      self,
      ui: Optional[DomUI],
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::create(DomUI *ui, QWidget
    *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui : Optional[DomUI]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::create(DomUI *ui,
    #      QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder6createEP5DomUI'
        'P7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder6createEP'
          '5DomUIP7QWidget')
    address = self.uglySide.call(
        ritual, self._addressOf(ui), self._addressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomWidget, QWidget)
  @overload(DomWidget, NoneType)
  def create(
      self,
      ui_widget: Optional[DomWidget],
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::QDesignerFormBuilder::create(DomWidget *ui_widget,
    QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::QDesignerFormBuilder::create(DomWidget
    #      *ui_widget, QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder6createEP9DomWi'
        'dgetP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder6createEP'
          '9DomWidgetP7QWidget')
    address = self.uglySide.call(
        ritual, self._addressOf(ui_widget), self._addressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomLayout, QLayout, QWidget)
  @overload(DomLayout, QLayout, NoneType)
  @overload(DomLayout, NoneType, QWidget)
  @overload(DomLayout, NoneType, NoneType)
  @overload(NoneType, QLayout, QWidget)
  @overload(NoneType, QLayout, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def create(
      self,
      ui_layout: Optional[DomLayout],
      layout: Optional[QLayout],
      parentWidget: Optional[QWidget],
  ) -> Optional[QLayout]:
    """
    Calls Qt's 'QLayout
    *qdesigner_internal::QDesignerFormBuilder::create(DomLayout *ui_layout,
    QLayout *layout, QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_layout : Optional[DomLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayout *qdesigner_internal::QDesignerFormBuilder::create(DomLayout
    #      *ui_layout, QLayout *layout, QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder6createEP9DomLa'
        'youtP7QLayoutP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder6createEP'
          '9DomLayoutP7QLayoutP7QWidget')
    address = self.uglySide.call(
        ritual,
        self._addressOf(ui_layout), self._addressOf(layout),
        self._addressOf(parentWidget),
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  @overload(QWidget, DomWidget)
  @overload(QWidget, NoneType)
  @overload(NoneType, DomWidget)
  @overload(NoneType, NoneType)
  @overload(QWidget, DomWidget, bool)
  @overload(QWidget, NoneType, bool)
  @overload(NoneType, DomWidget, bool)
  @overload(NoneType, NoneType, bool)
  def createDom(
      self,
      widget: Optional[QWidget],
      ui_parentWidget: Optional[DomWidget],
      recursive: bool = True,
  ) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget
    *qdesigner_internal::QDesignerFormBuilder::createDom(QWidget *widget,
    DomWidget *ui_parentWidget, bool recursive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ui_parentWidget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    recursive : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Optional[DomWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomWidget *qdesigner_internal::QDesignerFormBuilder::createDom(QWidget
    #      *widget, DomWidget *ui_parentWidget, bool recursive)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder9createDomEP7QW'
        'idgetP9DomWidgetb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder9createDo'
          'mEP7QWidgetP9DomWidgetb')
    address = self.uglySide.call(
        ritual,
        self._addressOf(widget), self._addressOf(ui_parentWidget), recursive,
    )
    from . import DomWidget
    return DomWidget._cuteAt(address)

  @overload(DomResources)
  @overload(NoneType)
  def createResources(self, resources: Optional[DomResources]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerFormBuilder::createResources(DomResources
    *resources)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    resources : Optional[DomResources]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::QDesignerFormBuilder::createResources(
    #      DomResources *resources)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder15createResourc'
        'esEP12DomResources')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder15createR'
          'esourcesEP12DomResources')
    self.uglySide.call(ritual, self._addressOf(resources))

  @overload(DomWidget, QWidget, QWidget)
  @overload(DomWidget, QWidget, NoneType)
  @overload(DomWidget, NoneType, QWidget)
  @overload(DomWidget, NoneType, NoneType)
  @overload(NoneType, QWidget, QWidget)
  @overload(NoneType, QWidget, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def addItem(
      self,
      ui_widget: Optional[DomWidget],
      widget: Optional[QWidget],
      parentWidget: Optional[QWidget],
  ) -> bool:
    """
    Calls Qt's 'bool
    qdesigner_internal::QDesignerFormBuilder::addItem(DomWidget *ui_widget,
    QWidget *widget, QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool qdesigner_internal::QDesignerFormBuilder::addItem(DomWidget
    #      *ui_widget, QWidget *widget, QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder7addItemEP9DomW'
        'idgetP7QWidgetS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder7addItemE'
          'P9DomWidgetP7QWidgetS4_')
    return self.uglySide.call(
        ritual,
        self._addressOf(ui_widget), self._addressOf(widget),
        self._addressOf(parentWidget),
    )

  @overload(DomLayoutItem, QLayoutItem, QLayout)
  @overload(DomLayoutItem, QLayoutItem, NoneType)
  @overload(DomLayoutItem, NoneType, QLayout)
  @overload(DomLayoutItem, NoneType, NoneType)
  @overload(NoneType, QLayoutItem, QLayout)
  @overload(NoneType, QLayoutItem, NoneType)
  @overload(NoneType, NoneType, QLayout)
  def addItem(
      self,
      ui_item: Optional[DomLayoutItem],
      item: Optional[QLayoutItem],
      layout: Optional[QLayout],
  ) -> bool:
    """
    Calls Qt's 'bool
    qdesigner_internal::QDesignerFormBuilder::addItem(DomLayoutItem *ui_item,
    QLayoutItem *item, QLayout *layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_item : Optional[DomLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool qdesigner_internal::QDesignerFormBuilder::addItem(DomLayoutItem
    #      *ui_item, QLayoutItem *item, QLayout *layout)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder7addItemEP13Dom'
        'LayoutItemP11QLayoutItemP7QLayout')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder7addItemE'
          'P13DomLayoutItemP11QLayoutItemP7QLayout')
    return self.uglySide.call(
        ritual,
        self._addressOf(ui_item), self._addressOf(item, 'QLayoutItem'),
        self._addressOf(layout),
    )

  @overload(str, str)
  def nameToIcon(self, filePath: str, qrcPath: str) -> QIcon:
    """
    Calls Qt's 'QIcon
    qdesigner_internal::QDesignerFormBuilder::nameToIcon(const QString
    &filePath, const QString &qrcPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    qrcPath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon qdesigner_internal::QDesignerFormBuilder::nameToIcon(const
    #      QString &filePath, const QString &qrcPath)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder10nameToIconERK'
        '7QStringS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder10nameToI'
          'conERK7QStringS3_')
    address = self.uglySide.call(ritual, filePath, qrcPath)
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  @overload(str, str)
  def nameToPixmap(self, filePath: str, qrcPath: str) -> QPixmap:
    """
    Calls Qt's 'QPixmap
    qdesigner_internal::QDesignerFormBuilder::nameToPixmap(const QString
    &filePath, const QString &qrcPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    qrcPath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap qdesigner_internal::QDesignerFormBuilder::nameToPixmap(const
    #      QString &filePath, const QString &qrcPath)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder12nameToPixmapE'
        'RK7QStringS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder12nameToP'
          'ixmapERK7QStringS3_')
    address = self.uglySide.call(ritual, filePath, qrcPath)
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QObject, QList[DomProperty])
  @overload(NoneType, QList[DomProperty])
  def applyProperties(
      self,
      o: Optional[QObject],
      properties: QList[DomProperty],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerFormBuilder::applyProperties(QObject *o,
    const QList<DomProperty *> &properties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    properties : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::QDesignerFormBuilder::applyProperties(QObject
    #      *o, const QList<DomProperty *> &properties)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder15applyProperti'
        'esEP7QObjectRK5QListIP11DomPropertyE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder15applyPr'
          'opertiesEP7QObjectRK5QListIP11DomPropertyE')
    self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), self._valueOf(properties),
    )

  @overload(DomWidget, QWidget, QWidget)
  @overload(DomWidget, QWidget, NoneType)
  @overload(DomWidget, NoneType, QWidget)
  @overload(DomWidget, NoneType, NoneType)
  @overload(NoneType, QWidget, QWidget)
  @overload(NoneType, QWidget, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def loadExtraInfo(
      self,
      ui_widget: Optional[DomWidget],
      widget: Optional[QWidget],
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerFormBuilder::loadExtraInfo(DomWidget
    *ui_widget, QWidget *widget, QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerformbuilder.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::QDesignerFormBuilder::loadExtraInfo(DomWidget
    #      *ui_widget, QWidget *widget, QWidget *parentWidget)
    ritual = (
        'ritual_ZN18qdesigner_internal20QDesignerFormBuilder13loadExtraInfo'
        'EP9DomWidgetP7QWidgetS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal20QDesignerFormBuilder13loadExt'
          'raInfoEP9DomWidgetP7QWidgetS4_')
    self.uglySide.call(
        ritual,
        self._addressOf(ui_widget), self._addressOf(widget),
        self._addressOf(parentWidget),
    )
