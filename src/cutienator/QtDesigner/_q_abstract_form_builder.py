"""
QAbstractFormBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractformbuilder.h, Qt 6.12.0. Changes made here are lost,
#  save '__doc__', written by hand on 2026-12-12, and 'load', 'save', written
#  by hand on 2026-12-15, and 'applyProperties', '__virtual_functions__',
#  '__virtual_turns__', 'create', 'loadExtraInfo', 'applyTabStops',
#  'createCustomWidgets', 'createConnections', 'createResources', 'addItem',
#  'saveExtraInfo', 'saveDom', 'createActionRefDom', 'createDom',
#  'saveConnections', 'saveCustomWidgets', 'saveTabStops', 'saveResources',
#  'saveButtonGroups', 'computeProperties', 'createProperty', 'layoutInfo',
#  'loadListWidgetExtraInfo', 'loadTreeWidgetExtraInfo',
#  'loadTableWidgetExtraInfo', 'loadComboBoxExtraInfo',
#  'loadButtonExtraInfo', 'loadItemViewExtraInfo', 'saveListWidgetExtraInfo',
#  'saveTreeWidgetExtraInfo', 'saveTableWidgetExtraInfo',
#  'saveComboBoxExtraInfo', 'saveButtonExtraInfo', 'saveItemViewExtraInfo',
#  'saveResource', 'saveText', 'toVariant', 'toString', 'propertyMap',
#  'setupColorGroup', 'saveColorGroup', 'setupBrush', 'saveBrush',
#  'initialize', 'setIconProperty', 'setPixmapProperty', 'domPixmap',
#  '_checkIconPaths', '_readPropertyList', '_checkProperties',
#  '_makePropertyList', '_lendProperties', '_handWidgetDom',
#  '_handLayoutDom', '_handLayoutItemDom', '_handSpacerDom',
#  '_handActionDom', '_handActionGroupDom', '_handActionRefDom',
#  '_handConnections', '_handCustomWidgets', '_handTabStops',
#  '_handResources', '_handProperties', '_handProperty',
#  'setResourceBuilder', 'resourceBuilder', 'setTextBuilder', 'textBuilder',
#  '_setBuilder', '__resource_builder_held__', '__text_builder_held__',
#  written by hand on 2026-12-21, and 'saveDom', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt. Taken out
#  by hand on 2026-12-21: '__virtual_left_out__', whose functions, each
#  giving or taking a Dom class, are now among the virtual functions.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals, Ugly
from ..QtGui import QPalette
from ._dom_children import (
    domCheckWhole,
    domChild,
    domEmpty,
    domEndLent,
    domHandBack,
    domHandBackList,
    domLend)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence, Tuple

  from ..QtCore import QDir, QIODevice, QMetaEnum, QMetaObject, QObject
  from ..QtCore import QVariant
  from ..QtGui import QAction, QActionGroup, QBrush
  from ..QtWidgets import QAbstractButton, QAbstractItemView, QButtonGroup
  from ..QtWidgets import QComboBox, QLayout, QLayoutItem, QListWidget
  from ..QtWidgets import QSpacerItem, QTableWidget, QTreeWidget, QWidget
  from . import DomAction, DomActionGroup, DomActionRef, DomBrush
  from . import DomButtonGroup, DomButtonGroups, DomColorGroup
  from . import DomConnections, DomCustomWidgets, DomLayout, DomLayoutItem
  from . import DomProperty, DomResourcePixmap, DomResources, DomSpacer
  from . import DomString, DomTabStops, DomUI, DomWidget
  from . import QResourceBuilder, QTextBuilder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractButton = WAIT['QAbstractButton']
  QAbstractItemView = WAIT['QAbstractItemView']
  QAction = WAIT['QAction']
  QActionGroup = WAIT['QActionGroup']
  QBrush = WAIT['QBrush']
  QButtonGroup = WAIT['QButtonGroup']
  QComboBox = WAIT['QComboBox']
  QDir = WAIT['QDir']
  QIODevice = WAIT['QIODevice']
  QLayout = WAIT['QLayout']
  QLayoutItem = WAIT['QLayoutItem']
  QListWidget = WAIT['QListWidget']
  QMetaObject = WAIT['QMetaObject']
  QObject = WAIT['QObject']
  QSpacerItem = WAIT['QSpacerItem']
  QTableWidget = WAIT['QTableWidget']
  QTreeWidget = WAIT['QTreeWidget']
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']
  DomAction = WAIT['DomAction']
  DomActionGroup = WAIT['DomActionGroup']
  DomBrush = WAIT['DomBrush']
  DomColorGroup = WAIT['DomColorGroup']
  DomConnections = WAIT['DomConnections']
  DomCustomWidgets = WAIT['DomCustomWidgets']
  DomLayout = WAIT['DomLayout']
  DomLayoutItem = WAIT['DomLayoutItem']
  DomProperty = WAIT['DomProperty']
  DomResources = WAIT['DomResources']
  DomString = WAIT['DomString']
  DomTabStops = WAIT['DomTabStops']
  DomUI = WAIT['DomUI']
  DomWidget = WAIT['DomWidget']
  QResourceBuilder = WAIT['QResourceBuilder']
  QTextBuilder = WAIT['QTextBuilder']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractFormBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractFormBuilder: a plain Python object standing
  in front of one C++ QAbstractFormBuilder.

  What exists
  -----------

  Every function of Qt's QAbstractFormBuilder that has a ritual and that
  Python can call so far, 63 names in all: 'workingDirectory',
  'setWorkingDirectory', 'load', 'save', 'errorString', 'addMenuAction',
  'applyPropertyInternally', 'createWidget', 'createLayout', 'createAction',
  'createActionGroup', 'checkProperty', 'reset', 'toolBarAreaMetaEnum';
  and, written by hand on 2026-12-21, the 45 giving or taking a Dom class
  of Qt Designer, a class of the XML of a .ui file, as 'DomUI',
  'DomWidget' or 'DomProperty': 'create', 'loadExtraInfo',
  'applyProperties', 'applyTabStops', 'createCustomWidgets',
  'createConnections', 'createResources', 'addItem', 'saveExtraInfo',
  'saveDom', 'createActionRefDom', 'createDom', 'saveConnections',
  'saveCustomWidgets', 'saveTabStops', 'saveResources', 'saveButtonGroups',
  'computeProperties', 'createProperty', 'layoutInfo',
  'loadListWidgetExtraInfo', 'loadTreeWidgetExtraInfo',
  'loadTableWidgetExtraInfo', 'loadComboBoxExtraInfo',
  'loadButtonExtraInfo', 'loadItemViewExtraInfo', 'saveListWidgetExtraInfo',
  'saveTreeWidgetExtraInfo', 'saveTableWidgetExtraInfo',
  'saveComboBoxExtraInfo', 'saveButtonExtraInfo', 'saveItemViewExtraInfo',
  'saveResource', 'saveText', 'toVariant', 'toString', 'propertyMap',
  'setupColorGroup', 'saveColorGroup', 'setupBrush', 'saveBrush',
  'initialize', 'setIconProperty', 'setPixmapProperty', 'domPixmap'; and,
  written by hand on 2026-12-21 too, the 4 giving or taking a
  QResourceBuilder or a QTextBuilder, what the form builder reads and
  writes the icons, pictures and texts of a form with:
  'setResourceBuilder', 'resourceBuilder', 'setTextBuilder',
  'textBuilder'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractFormBuilder::~QAbstractFormBuilder()': the destructor:
    Python never removes a C++ QAbstractFormBuilder.

  What has no ritual
  ------------------

  5 of the 82 functions Qt declares: 4 forbidden, the copy and the move,
  which Qt deletes; and 'toolbarAreaFromDOMAttributes', which is private.

  What to expect
  --------------

  - The C++ QAbstractFormBuilder is created at the first use, not by
    'QAbstractFormBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. Of the functions giving or taking a Dom class, one
    refuses None where Qt reads the object without looking, and takes it
    elsewhere, as Qt does.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QAbstractFormBuilder.
  - A class of a program built on QAbstractFormBuilder can write anew each
    function Qt calls itself, those giving or taking a Dom class among
    them, as 'create' and 'createDom': Qt calls it as 'load' and 'save'
    read and write a form. Each Dom object Qt hands such a function is
    lent for that call alone, as Qt deletes the form it read when 'load'
    ends: what the program keeps of it, and what it read of it, raises
    'RuntimeError' from then on. A Dom object such a function gives back,
    as a DomWidget from 'createDom', is the program's own, new or of
    Qt's own 'createDom', and is Qt's from then on: its use ends as it is
    given. One Qt lent, or one in a form already, is refused with
    'ValueError', as Qt would delete it twice; None, where Qt reads what
    it is given without looking, with 'TypeError'.
  - Qt asks 'createDom' apart for an item of a layout (a QLayoutItem),
    for a layout (a QLayout) and for a spacer (a QSpacerItem), and wants
    a DomLayoutItem, a DomLayout and a DomSpacer back. The item is handed
    as a QLayoutItem and no more, as C++ hands it, so that a function
    written for a QLayoutItem answers it; a layout and a spacer are
    handed as what they are, and Python's dispatch may hand them to a
    'createDom' the program wrote for a QLayoutItem as well, where what
    it gives back is refused with 'TypeError'. A class writing one for a
    QLayoutItem then writes one for a QLayout and one for a QSpacerItem
    too, before it, as the dispatch tries them in the order written; each
    may give what 'super().createDom(...)' gives.
  - A QResourceBuilder or a QTextBuilder handed over by
    'setResourceBuilder' or 'setTextBuilder' is Qt's from then on, and the
    form builder holds it; the one Qt deletes for it raises
    'RuntimeError' from then on.
  - A Dom object holding a DomProperty, a DomBrush or a DomLayoutItem whose
    kind names a child 'take...' took out is refused with 'ValueError'
    before Qt reads it, as Qt reads that child without looking; see
    '_dom_children.domCheckWhole'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def toolBarAreaMetaEnum() -> QMetaEnum:
    """
    Calls Qt's 'QMetaEnum QAbstractFormBuilder::toolBarAreaMetaEnum()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#toolBarAreaMetaEnum

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QMetaEnum QAbstractFormBuilder::toolBarAreaMetaEnum()
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN20QAbstractFormBuilder19toolBarAreaMetaEnumEv',
    )
    from ..QtCore import QMetaEnum
    return QMetaEnum._cuteOwning(address)

  @staticmethod
  @overload(DomString)
  @overload(NoneType)
  def toString(str: Optional[DomString]) -> str:
    """
    Calls Qt's 'QString QAbstractFormBuilder::toString(const DomString
    *str)', written by hand on 2026-12-21: the text 'str' holds, or ''
    for None.

    Parameters
    ----------

    str : Optional[DomString]
      The element of the form, which Qt reads for the call alone, or None.
    """
    domCheckWhole(str, 'toString')
    #  QString QAbstractFormBuilder::toString(const DomString *str)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_abstract_form_builder_toString',
        CuteMixin._lentAddressOf(str),
    )

  @staticmethod
  @overload(list)
  @overload(tuple)
  def propertyMap(properties: Sequence[DomProperty]) -> Dict[str, Any]:
    """
    Calls Qt's 'QAbstractFormBuilder::DomPropertyHash
    QAbstractFormBuilder::propertyMap(const QList<DomProperty *>
    &properties)', written by hand on 2026-12-21: each DomProperty by its
    name, as Qt's 'QHash<QString, DomProperty *>' holds them; of two of
    one name, the last.

    Parameters
    ----------

    properties : Sequence[DomProperty]
      Each a DomProperty, which Qt reads for the call alone.

    Returns
    -------

    Dict[str, DomProperty]
      The same cute objects as were handed, by name.

    Raises
    ------

    TypeError
      None or an object of another class in 'properties'.
    """
    domCheckWhole(properties, 'propertyMap')
    #  QAbstractFormBuilder::DomPropertyHash
    #      QAbstractFormBuilder::propertyMap(const QList<DomProperty *>
    #      &properties)
    items = QAbstractFormBuilder._checkProperties('propertyMap', properties)
    addresses = [
        CuteMixin._lentAddressOf(item, 'DomProperty') for item in items]
    byAddress = dict(zip(addresses, items))
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    prefix = 'ritual_cute_q_abstract_form_builder_'
    hashed = Rituals.callFrom(
        'QtDesigner', prefix + 'propertyMap',
        ctypes.addressof(array), len(addresses),
    )
    out = {}  # type: Dict[str, Any]
    try:
      count = Rituals.callFrom(
          'QtDesigner', prefix + 'property_hash_count', hashed)
      for place in range(count):
        name = Rituals.callFrom(
            'QtDesigner', prefix + 'property_hash_key', hashed, place)
        one = Rituals.callFrom(
            'QtDesigner', prefix + 'property_hash_value', hashed, place)
        out[name] = byAddress[one]
    finally:
      Rituals.callFrom(
          'QtDesigner', prefix + 'property_hash_delete', hashed)
    return out

  @staticmethod
  @overload(DomProperty)
  def domPixmap(p: DomProperty) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'const DomResourcePixmap *QAbstractFormBuilder::domPixmap(
    const DomProperty *p)', written by hand on 2026-12-21: the picture 'p'
    holds, which lives inside it, as 'p.elementPixmap()' gives it.

    Parameters
    ----------

    p : DomProperty
      The element of the form, which Qt reads for the call alone.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child of 'p'. None where 'p' holds no picture; for an icon Qt
      also writes a warning.
    """
    domCheckWhole(p, 'domPixmap')
    #  const DomResourcePixmap *QAbstractFormBuilder::domPixmap(const
    #      DomProperty *p)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_abstract_form_builder_domPixmap',
        CuteMixin._lentAddressOf(p),
    )
    from . import DomResourcePixmap
    return domChild(p, DomResourcePixmap, 'Pixmap', address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractFormBuilder'

  #  A C++ QAbstractFormBuilder Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractFormBuilder'

  #  The functions Qt calls itself that QAbstractFormBuilder is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes. Written by hand on 2026-12-21 from where a
  #  Dom class is named: Qt lends each Dom object it hands a function for
  #  the call alone, as it deletes the form it read when 'load' ends, so
  #  each goes as a 'value' would: what the program keeps of it ends with
  #  the call, as Qt copies none (see 'CuteMixin._settleSides'). What a
  #  function gives back of a Dom class goes as 'memory', the address
  #  '__virtual_turns__' gives; see '_dom_children.domHandBack'.
  __virtual_functions__ = {
      'load': (
          ('_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'save': (
          ('_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'addMenuAction': (
          ('_ZN20QAbstractFormBuilder13addMenuActionEP7QAction',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QAction'),
           )),
      ),
      'createWidget': (
          ('_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS2_',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'text', ''),
           )),
      ),
      'createLayout': (
          ('_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS2_',
           ('address', 'address', 'QtWidgets:QLayout'),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'createAction': (
          ('_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString',
           ('address', 'address', 'QtGui:QAction'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'createActionGroup': (
          ('_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QStrin'
           'g',
           ('address', 'address', 'QtGui:QActionGroup'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'checkProperty': (
          ('_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'loadExtraInfo': (
          ('_ZN20QAbstractFormBuilder13loadExtraInfoEP9DomWidgetP7QWidgetS3'
           '_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'create': (
          ('_ZN20QAbstractFormBuilder6createEP5DomUIP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
          ('_ZN20QAbstractFormBuilder6createEP9DomWidgetP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'value', 'QtDesigner:DomWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
          ('_ZN20QAbstractFormBuilder6createEP9DomLayoutP7QLayoutP7QWidget',
           ('address', 'address', 'QtWidgets:QLayout'),
           (
               ('address', 'value', 'QtDesigner:DomLayout'),
               ('address', 'address', 'QtWidgets:QLayout'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
          ('_ZN20QAbstractFormBuilder6createEP13DomLayoutItemP7QLayoutP7QWi'
           'dget',
           ('address', 'address', 'QtWidgets:QLayoutItem'),
           (
               ('address', 'value', 'QtDesigner:DomLayoutItem'),
               ('address', 'address', 'QtWidgets:QLayout'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
          ('_ZN20QAbstractFormBuilder6createEP9DomActionP7QObject',
           ('address', 'address', 'QtGui:QAction'),
           (
               ('address', 'value', 'QtDesigner:DomAction'),
               ('address', 'address', 'QtCore:QObject'),
           )),
          ('_ZN20QAbstractFormBuilder6createEP14DomActionGroupP7QObject',
           ('address', 'address', 'QtGui:QActionGroup'),
           (
               ('address', 'value', 'QtDesigner:DomActionGroup'),
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'applyProperties': (
          ('_ZN20QAbstractFormBuilder15applyPropertiesEP7QObjectRK5QListIP1'
           '1DomPropertyE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'memory', ''),
           )),
      ),
      'applyTabStops': (
          ('_ZN20QAbstractFormBuilder13applyTabStopsEP7QWidgetP11DomTabStop'
           's',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'value', 'QtDesigner:DomTabStops'),
           )),
      ),
      'createCustomWidgets': (
          ('_ZN20QAbstractFormBuilder19createCustomWidgetsEP16DomCustomWidg'
           'ets',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomCustomWidgets'),
           )),
      ),
      'createConnections': (
          ('_ZN20QAbstractFormBuilder17createConnectionsEP14DomConnectionsP'
           '7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomConnections'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'createResources': (
          ('_ZN20QAbstractFormBuilder15createResourcesEP12DomResources',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomResources'),
           )),
      ),
      'addItem': (
          ('_ZN20QAbstractFormBuilder7addItemEP13DomLayoutItemP11QLayoutIte'
           'mP7QLayout',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomLayoutItem'),
               ('address', 'address', 'QtWidgets:QLayoutItem'),
               ('address', 'address', 'QtWidgets:QLayout'),
           )),
          ('_ZN20QAbstractFormBuilder7addItemEP9DomWidgetP7QWidgetS3_',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'saveExtraInfo': (
          ('_ZN20QAbstractFormBuilder13saveExtraInfoEP7QWidgetP9DomWidgetS3'
           '_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'value', 'QtDesigner:DomWidget'),
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
      ),
      'saveDom': (
          ('_ZN20QAbstractFormBuilder7saveDomEP5DomUIP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'createActionRefDom': (
          ('_ZN20QAbstractFormBuilder18createActionRefDomEP7QAction',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtGui:QAction'),
           )),
      ),
      'createDom': (
          ('_ZN20QAbstractFormBuilder9createDomEP7QWidgetP9DomWidgetb',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'value', 'QtDesigner:DomWidget'),
               ('bool', 'number', ''),
           )),
          ('_ZN20QAbstractFormBuilder9createDomEP7QLayoutP9DomLayoutP9DomWi'
           'dget',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtWidgets:QLayout'),
               ('address', 'value', 'QtDesigner:DomLayout'),
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
          ('_ZN20QAbstractFormBuilder9createDomEP11QLayoutItemP9DomLayoutP9'
           'DomWidget',
           ('address', 'memory', ''),
           (
               ('address', 'memory', ''),
               ('address', 'value', 'QtDesigner:DomLayout'),
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
          ('_ZN20QAbstractFormBuilder9createDomEP11QSpacerItemP9DomLayoutP9'
           'DomWidget',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtWidgets:QSpacerItem'),
               ('address', 'value', 'QtDesigner:DomLayout'),
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
          ('_ZN20QAbstractFormBuilder9createDomEP7QAction',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtGui:QAction'),
           )),
          ('_ZN20QAbstractFormBuilder9createDomEP12QActionGroup',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtGui:QActionGroup'),
           )),
      ),
      'saveConnections': (
          ('_ZN20QAbstractFormBuilder15saveConnectionsEv',
           ('address', 'memory', ''),
           ()),
      ),
      'saveCustomWidgets': (
          ('_ZN20QAbstractFormBuilder17saveCustomWidgetsEv',
           ('address', 'memory', ''),
           ()),
      ),
      'saveTabStops': (
          ('_ZN20QAbstractFormBuilder12saveTabStopsEv',
           ('address', 'memory', ''),
           ()),
      ),
      'saveResources': (
          ('_ZN20QAbstractFormBuilder13saveResourcesEv',
           ('address', 'memory', ''),
           ()),
      ),
      'computeProperties': (
          ('_ZN20QAbstractFormBuilder17computePropertiesEP7QObject',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'createProperty': (
          ('_ZN20QAbstractFormBuilder14createPropertyEP7QObjectRK7QStringRK'
           '8QVariant',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'layoutInfo': (
          ('_ZN20QAbstractFormBuilder10layoutInfoEP9DomLayoutP7QObjectPiS4_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomLayout'),
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'number given back', 'int'),
               ('address', 'number given back', 'int'),
           )),
      ),
  }

  #  The function of this class C++ calls in the place of the one a class
  #  of the program wrote, for a function giving a Dom object or taking a
  #  list of them, by the name or by the key; see 'CuteMixin.
  #  _createTakenCall'. Written by hand on 2026-12-21.
  __virtual_turns__ = {
      'applyProperties': '_lendProperties',
      '_ZN20QAbstractFormBuilder9createDomEP7QWidgetP9DomWidgetb': (
          '_handWidgetDom'),
      '_ZN20QAbstractFormBuilder9createDomEP7QLayoutP9DomLayoutP9DomWidget':
          '_handLayoutDom',
      '_ZN20QAbstractFormBuilder9createDomEP11QLayoutItemP9DomLayoutP9DomW'
      'idget': '_handLayoutItemDom',
      '_ZN20QAbstractFormBuilder9createDomEP11QSpacerItemP9DomLayoutP9DomW'
      'idget': '_handSpacerDom',
      '_ZN20QAbstractFormBuilder9createDomEP7QAction': '_handActionDom',
      '_ZN20QAbstractFormBuilder9createDomEP12QActionGroup': (
          '_handActionGroupDom'),
      'createActionRefDom': '_handActionRefDom',
      'saveConnections': '_handConnections',
      'saveCustomWidgets': '_handCustomWidgets',
      'saveTabStops': '_handTabStops',
      'saveResources': '_handResources',
      'computeProperties': '_handProperties',
      'createProperty': '_handProperty',
  }

  #  Fallback Variables

  #  Private Variables
  #  The QResourceBuilder and the QTextBuilder the form builder was handed
  #  by 'setResourceBuilder' and 'setTextBuilder', held while Qt holds
  #  them: Qt calls the functions a class of the program wrote anew on
  #  them (the ledger's P189). Written by hand on 2026-12-21.
  __resource_builder_held__: Optional[Any] = None
  __text_builder_held__: Optional[Any] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def workingDirectory(self) -> QDir:
    """
    Calls Qt's 'QDir QAbstractFormBuilder::workingDirectory() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#workingDirectory

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """
    #  QDir QAbstractFormBuilder::workingDirectory() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractFormBuilder16workingDirectoryEv',
    )
    from ..QtCore import QDir
    return QDir._cuteOwning(address)

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QAbstractFormBuilder::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractFormBuilder::errorString() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractFormBuilder11errorStringEv',
    )

  @overload(QObject, str)
  @overload(NoneType, str)
  def checkProperty(self, obj: Optional[QObject], prop: str) -> bool:
    """
    Calls Qt's 'bool QAbstractFormBuilder::checkProperty(QObject *obj, const
    QString &prop) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#checkProperty

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prop : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QAbstractFormBuilder::checkProperty(QObject *obj, const QString
    #      &prop) const
    ritual = (
        'ritual_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QStrin'
        'g')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7'
          'QString')
    return self.uglySide.call(ritual, self._addressOf(obj), prop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDir)
  def setWorkingDirectory(self, directory: QDir) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setWorkingDirectory(const QDir
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#setWorkingDirectory

    Parameters
    ----------

    directory : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.
    """
    #  void QAbstractFormBuilder::setWorkingDirectory(const QDir &directory)
    self.uglySide.call(
        'ritual_ZN20QAbstractFormBuilder19setWorkingDirectoryERK4QDir',
        self._valueOf(directory),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFormBuilder::QAbstractFormBuilder()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#QAbstractFormBuilder
    """
    #  QAbstractFormBuilder::QAbstractFormBuilder()
    self._noteCreation(QAbstractFormBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN20QAbstractFormBuilderC1Ev',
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

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QWidget)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def load(
      self,
      dev: Optional[QIODevice],
      parentWidget: Optional[QWidget] = None,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
    *parentWidget)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#load

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
    #      *parentWidget)
    ritual = 'ritual_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget')
    address = self.uglySide.call(
        ritual, self._lentAddressOf(dev), self._addressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(QIODevice, QWidget)
  @overload(NoneType, QWidget)
  def save(
      self,
      dev: Optional[QIODevice],
      widget: QWidget,
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::save(QIODevice *dev, QWidget
    *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#save

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt writes into for
      the call alone: it stays Python's own. None is passed on as no object.

    widget : QWidget
      Passed on as the address of its C++ object.
    """
    #  void QAbstractFormBuilder::save(QIODevice *dev, QWidget *widget)
    ritual = 'ritual_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget')
    self.uglySide.call(
        ritual, self._lentAddressOf(dev), self._addressOf(widget),
    )

  @overload(QAction)
  @overload(NoneType)
  def addMenuAction(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::addMenuAction(QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#addMenuAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractFormBuilder::addMenuAction(QAction *action)
    ritual = 'ritual_ZN20QAbstractFormBuilder13addMenuActionEP7QAction'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QAbstractFormBuilder13addMenuActionEP7QAction'
    self.uglySide.call(ritual, self._addressOf(action))

  @overload(QObject, str, QVariant)
  @overload(NoneType, str, QVariant)
  def applyPropertyInternally(
      self,
      o: Optional[QObject],
      propertyName: str,
      value: QVariant,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractFormBuilder::applyPropertyInternally(QObject
    *o, const QString &propertyName, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#applyPropertyInternally

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QAbstractFormBuilder::applyPropertyInternally(QObject *o, const
    #      QString &propertyName, const QVariant &value)
    return self.uglySide.call(
        'ritual_ZN20QAbstractFormBuilder23applyPropertyInternallyEP7QObject'
        'RK7QStringRK8QVariant',
        self._addressOf(o), propertyName, self._valueOf(value),
    )

  @overload(str, QWidget, str)
  @overload(str, NoneType, str)
  def createWidget(
      self,
      widgetName: str,
      parentWidget: Optional[QWidget],
      name: str,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QAbstractFormBuilder::createWidget(const QString
    &widgetName, QWidget *parentWidget, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createWidget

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
    #  QWidget *QAbstractFormBuilder::createWidget(const QString &widgetName,
    #      QWidget *parentWidget, const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QW'
          'idgetS2_')
    address = self.uglySide.call(
        ritual, widgetName, self._addressOf(parentWidget), name,
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(str, QObject, str)
  @overload(str, NoneType, str)
  def createLayout(
      self,
      layoutName: str,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QLayout]:
    """
    Calls Qt's 'QLayout *QAbstractFormBuilder::createLayout(const QString
    &layoutName, QObject *parent, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createLayout

    Parameters
    ----------

    layoutName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayout *QAbstractFormBuilder::createLayout(const QString &layoutName,
    #      QObject *parent, const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QO'
          'bjectS2_')
    address = self.uglySide.call(
        ritual, layoutName, self._addressOf(parent), name,
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  @overload(QObject, str)
  @overload(NoneType, str)
  def createAction(
      self,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QAbstractFormBuilder::createAction(QObject *parent,
    const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createAction

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QAbstractFormBuilder::createAction(QObject *parent, const
    #      QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QS'
          'tring')
    address = self.uglySide.call(ritual, self._addressOf(parent), name)
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @overload(QObject, str)
  @overload(NoneType, str)
  def createActionGroup(
      self,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QActionGroup]:
    """
    Calls Qt's 'QActionGroup *QAbstractFormBuilder::createActionGroup(QObject
    *parent, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createActionGroup

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QActionGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QActionGroup *QAbstractFormBuilder::createActionGroup(QObject *parent,
    #      const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QSt'
        'ring')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder17createActionGroupEP7QObject'
          'RK7QString')
    address = self.uglySide.call(ritual, self._addressOf(parent), name)
    from ..QtGui import QActionGroup
    return QActionGroup._cuteAt(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#reset
    """
    #  void QAbstractFormBuilder::reset()
    self.uglySide.call('ritual_ZN20QAbstractFormBuilder5resetEv')

  #  The functions below give or take a Dom class of Qt Designer's
  #  'ui4_p.h', written by hand on 2026-12-21; see '__doc__'. Each runs
  #  Qt's own of QAbstractFormBuilder, also where a class of the program
  #  wrote the name anew, as 'super().create(...)' asks.

  @overload(DomUI, QWidget)
  @overload(DomUI, NoneType)
  def create(
      self,
      ui: DomUI,
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's own 'QWidget *QAbstractFormBuilder::create(DomUI *ui,
    QWidget *parentWidget)': makes the window of the form 'ui', under
    'parentWidget'. 'load' calls it with the form it read.

    Parameters
    ----------

    ui : DomUI
      The form, which Qt reads for the call alone.

    parentWidget : Optional[QWidget]
      The parent of the window, which stays the program's own, or None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for the window. None when Qt made none.
    """
    domCheckWhole(ui, 'create')
    #  QWidget *QAbstractFormBuilder::create(DomUI *ui, QWidget
    #      *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP5DomUIP7QWidget',
        self._lentAddressOf(ui), self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomWidget, QWidget)
  @overload(DomWidget, NoneType)
  def create(
      self,
      ui_widget: DomWidget,
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's own 'QWidget *QAbstractFormBuilder::create(DomWidget
    *ui_widget, QWidget *parentWidget)': makes the widget 'ui_widget'
    tells of, and those inside it, under 'parentWidget'.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    parentWidget : Optional[QWidget]
      The parent of the widget, which stays the program's own, or None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for the widget. None when Qt made none,
      as for a class it does not know.
    """
    domCheckWhole(ui_widget, 'create')
    #  QWidget *QAbstractFormBuilder::create(DomWidget *ui_widget, QWidget
    #      *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP9DomWidgetP7QWidget',
        self._lentAddressOf(ui_widget), self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomLayout, QLayout, QWidget)
  @overload(DomLayout, QLayout, NoneType)
  @overload(DomLayout, NoneType, QWidget)
  def create(
      self,
      ui_layout: DomLayout,
      layout: Optional[QLayout],
      parentWidget: Optional[QWidget],
  ) -> Optional[QLayout]:
    """
    Calls Qt's own 'QLayout *QAbstractFormBuilder::create(DomLayout
    *ui_layout, QLayout *layout, QWidget *parentWidget)': makes the
    layout 'ui_layout' tells of, inside 'layout', or else on
    'parentWidget'. Not both are None: Qt reads one of them without
    looking.

    Parameters
    ----------

    ui_layout : DomLayout
      The layout of the form, which Qt reads for the call alone.

    layout : Optional[QLayout]
      The layout it goes inside, which stays the program's own, or None.

    parentWidget : Optional[QWidget]
      The widget it goes on, which stays the program's own, or None.

    Returns
    -------

    Optional[QLayout]
      The cute object standing for the layout. None when Qt made none.
    """
    domCheckWhole(ui_layout, 'create')
    #  QLayout *QAbstractFormBuilder::create(DomLayout *ui_layout, QLayout
    #      *layout, QWidget *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP9DomLayoutP7QLayoutP7'
        'QWidget',
        self._lentAddressOf(ui_layout), self._lentAddressOf(layout),
        self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  @overload(DomLayoutItem, QLayout, QWidget)
  @overload(DomLayoutItem, QLayout, NoneType)
  def create(
      self,
      ui_layoutItem: DomLayoutItem,
      layout: QLayout,
      parentWidget: Optional[QWidget],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's own 'QLayoutItem *QAbstractFormBuilder::create(DomLayoutItem
    *ui_layoutItem, QLayout *layout, QWidget *parentWidget)': makes the
    item of 'layout' that 'ui_layoutItem' tells of, a widget, a layout or
    a spacer, without adding it to 'layout'; see 'addItem'.

    Parameters
    ----------

    ui_layoutItem : DomLayoutItem
      The item of the form, which Qt reads for the call alone.

    layout : QLayout
      The layout the item is made for, which stays the program's own.

    parentWidget : Optional[QWidget]
      The widget a widget of the item goes on, or None.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for the new item, which nothing holds
      until it is added to a layout. None when Qt made none.
    """
    domCheckWhole(ui_layoutItem, 'create')
    #  QLayoutItem *QAbstractFormBuilder::create(DomLayoutItem
    #      *ui_layoutItem, QLayout *layout, QWidget *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP13DomLayoutItemP7QLay'
        'outP7QWidget',
        self._lentAddressOf(ui_layoutItem), self._lentAddressOf(layout),
        self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(DomAction, QObject)
  @overload(DomAction, NoneType)
  def create(
      self,
      ui_action: DomAction,
      parent: Optional[QObject],
  ) -> Optional[QAction]:
    """
    Calls Qt's own 'QAction *QAbstractFormBuilder::create(DomAction
    *ui_action, QObject *parent)': makes the action 'ui_action' tells of,
    under 'parent'.

    Parameters
    ----------

    ui_action : DomAction
      The action of the form, which Qt reads for the call alone.

    parent : Optional[QObject]
      The parent of the action, which stays the program's own, or None.

    Returns
    -------

    Optional[QAction]
      The cute object standing for the action. None when Qt made none.
    """
    domCheckWhole(ui_action, 'create')
    #  QAction *QAbstractFormBuilder::create(DomAction *ui_action, QObject
    #      *parent)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP9DomActionP7QObject',
        self._lentAddressOf(ui_action), self._lentAddressOf(parent),
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @overload(DomActionGroup, QObject)
  @overload(DomActionGroup, NoneType)
  def create(
      self,
      ui_action_group: DomActionGroup,
      parent: Optional[QObject],
  ) -> Optional[QActionGroup]:
    """
    Calls Qt's own 'QActionGroup *QAbstractFormBuilder::create(
    DomActionGroup *ui_action_group, QObject *parent)': makes the group of
    actions 'ui_action_group' tells of, and its actions, under 'parent'.

    Parameters
    ----------

    ui_action_group : DomActionGroup
      The group of the form, which Qt reads for the call alone.

    parent : Optional[QObject]
      The parent of the group, which stays the program's own, or None.

    Returns
    -------

    Optional[QActionGroup]
      The cute object standing for the group. None when Qt made none.
    """
    domCheckWhole(ui_action_group, 'create')
    #  QActionGroup *QAbstractFormBuilder::create(DomActionGroup
    #      *ui_action_group, QObject *parent)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder6createEP14DomActionGroupP7QOb'
        'ject',
        self._lentAddressOf(ui_action_group), self._lentAddressOf(parent),
    )
    from ..QtGui import QActionGroup
    return QActionGroup._cuteAt(address)

  @overload(DomWidget, QWidget, QWidget)
  @overload(DomWidget, QWidget, NoneType)
  def loadExtraInfo(
      self,
      ui_widget: DomWidget,
      widget: QWidget,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::loadExtraInfo(DomWidget
    *ui_widget, QWidget *widget, QWidget *parentWidget)': fills 'widget',
    a list, tree, table, combo box, button or item view, with what
    'ui_widget' holds for it, its items or columns.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    widget : QWidget
      The widget Qt made of it, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadExtraInfo')
    #  void QAbstractFormBuilder::loadExtraInfo(DomWidget *ui_widget,
    #      QWidget *widget, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder13loadExtraInfoEP9DomWidgetP7Q'
        'WidgetS3_',
        self._lentAddressOf(ui_widget), self._lentAddressOf(widget),
        self._lentAddressOf(parentWidget),
    )

  @overload(QObject, list)
  @overload(QObject, tuple)
  def applyProperties(
      self,
      o: QObject,
      properties: Sequence[DomProperty],
  ) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::applyProperties(QObject *o,
    const QList<DomProperty *> &properties)': sets each property of 'o'
    the list tells of, by its name. Qt hands the 'applyProperties' a
    class of a program writes the properties of each widget, layout and
    action of the form as a list, each lent for that call alone.

    Parameters
    ----------

    o : QObject
      The object whose properties are set, which stays the program's own.

    properties : Sequence[DomProperty]
      Each a DomProperty, which Qt reads for the call alone.

    Raises
    ------

    TypeError
      None or an object of another class in 'properties'.
    """
    domCheckWhole(properties, 'applyProperties')
    #  void QAbstractFormBuilder::applyProperties(QObject *o, const
    #      QList<DomProperty *> &properties)
    listed = self._makePropertyList('applyProperties', properties)
    try:
      self.uglySide.call(
          'ritual_own_ZN20QAbstractFormBuilder15applyPropertiesEP7QObjectRK'
          '5QListIP11DomPropertyE',
          self._lentAddressOf(o), listed,
      )
    finally:
      Rituals.callFrom(
          'QtDesigner',
          'ritual_cute_q_abstract_form_builder_property_list_delete',
          listed,
      )

  @overload(QWidget, DomTabStops)
  @overload(QWidget, NoneType)
  def applyTabStops(
      self,
      widget: QWidget,
      tabStops: Optional[DomTabStops],
  ) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::applyTabStops(QWidget
    *widget, DomTabStops *tabStops)': sets the order the Tab key goes
    through the widgets of 'widget' in, by their names. Nothing for None.

    Parameters
    ----------

    widget : QWidget
      The window, which stays the program's own.

    tabStops : Optional[DomTabStops]
      The order of the form, which Qt reads for the call alone, or None.
    """
    domCheckWhole(tabStops, 'applyTabStops')
    #  void QAbstractFormBuilder::applyTabStops(QWidget *widget, DomTabStops
    #      *tabStops)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder13applyTabStopsEP7QWidgetP11Do'
        'mTabStops',
        self._lentAddressOf(widget), self._lentAddressOf(tabStops),
    )

  @overload(DomCustomWidgets)
  @overload(NoneType)
  def createCustomWidgets(self, a0: Optional[DomCustomWidgets]) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::createCustomWidgets(
    DomCustomWidgets *)', which does nothing: QFormBuilder and a class of
    a program write it anew, to learn of the widgets of the form that are
    no class of Qt.

    Parameters
    ----------

    a0 : Optional[DomCustomWidgets]
      The widgets of the form of no class of Qt, or None.
    """
    domCheckWhole(a0, 'createCustomWidgets')
    #  void QAbstractFormBuilder::createCustomWidgets(DomCustomWidgets *)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder19createCustomWidgetsEP16DomCu'
        'stomWidgets',
        self._lentAddressOf(a0),
    )

  @overload(DomConnections, QWidget)
  @overload(DomConnections, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def createConnections(
      self,
      a0: Optional[DomConnections],
      a1: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::createConnections(
    DomConnections *, QWidget *)', which does nothing: QFormBuilder writes
    it anew, and connects the signals of the form to its slots.

    Parameters
    ----------

    a0 : Optional[DomConnections]
      The connections of the form, or None.

    a1 : Optional[QWidget]
      The window, or None.
    """
    domCheckWhole(a0, 'createConnections')
    #  void QAbstractFormBuilder::createConnections(DomConnections *,
    #      QWidget *)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder17createConnectionsEP14DomConn'
        'ectionsP7QWidget',
        self._lentAddressOf(a0), self._lentAddressOf(a1),
    )

  @overload(DomResources)
  @overload(NoneType)
  def createResources(self, a0: Optional[DomResources]) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::createResources(DomResources
    *)', which does nothing: a class of a program writes it anew, to learn
    of the resource files the form names.

    Parameters
    ----------

    a0 : Optional[DomResources]
      The resource files of the form, or None.
    """
    domCheckWhole(a0, 'createResources')
    #  void QAbstractFormBuilder::createResources(DomResources *)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder15createResourcesEP12DomResour'
        'ces',
        self._lentAddressOf(a0),
    )

  @overload(DomLayoutItem, QLayoutItem, QLayout)
  def addItem(
      self,
      ui_item: DomLayoutItem,
      item: QLayoutItem,
      layout: QLayout,
  ) -> bool:
    """
    Calls Qt's own 'bool QAbstractFormBuilder::addItem(DomLayoutItem
    *ui_item, QLayoutItem *item, QLayout *layout)': adds 'item' to
    'layout', in the row and column of 'ui_item' for a grid or a form.

    Parameters
    ----------

    ui_item : DomLayoutItem
      The item of the form, which Qt reads for the call alone.

    item : QLayoutItem
      The item, which 'layout' holds from here on.

    layout : QLayout
      The layout, which stays the program's own.

    Returns
    -------

    bool
      False when 'item' holds no widget, layout or spacer, and was not
      added.
    """
    domCheckWhole(ui_item, 'addItem')
    #  bool QAbstractFormBuilder::addItem(DomLayoutItem *ui_item,
    #      QLayoutItem *item, QLayout *layout)
    return self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder7addItemEP13DomLayoutItemP11QL'
        'ayoutItemP7QLayout',
        self._lentAddressOf(ui_item), self._addressOf(item),
        self._lentAddressOf(layout),
    )

  @overload(DomWidget, QWidget, QWidget)
  @overload(DomWidget, QWidget, NoneType)
  def addItem(
      self,
      ui_widget: DomWidget,
      widget: QWidget,
      parentWidget: Optional[QWidget],
  ) -> bool:
    """
    Calls Qt's own 'bool QAbstractFormBuilder::addItem(DomWidget
    *ui_widget, QWidget *widget, QWidget *parentWidget)': adds 'widget' to
    'parentWidget' as a page, a tab, a dock or the like where the parent
    holds such, as 'ui_widget' says. Nothing for no parent.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    widget : QWidget
      The widget, which the parent holds from here on.

    parentWidget : Optional[QWidget]
      The parent, or None.

    Returns
    -------

    bool
      Whether Qt took it.
    """
    domCheckWhole(ui_widget, 'addItem')
    #  bool QAbstractFormBuilder::addItem(DomWidget *ui_widget, QWidget
    #      *widget, QWidget *parentWidget)
    return self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder7addItemEP9DomWidgetP7QWidgetS'
        '3_',
        self._lentAddressOf(ui_widget), self._addressOf(widget),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomLayout, QObject)
  @overload(DomLayout, NoneType)
  def layoutInfo(
      self,
      layout: DomLayout,
      parent: Optional[QObject],
  ) -> Tuple[int, int]:
    """
    Calls Qt's own 'void QAbstractFormBuilder::layoutInfo(DomLayout
    *layout, QObject *parent, int *margin, int *spacing)': the margin and
    the spacing 'layout' sets, each -2147483648 where it sets none.

    Parameters
    ----------

    layout : DomLayout
      The layout of the form, which Qt reads for the call alone.

    parent : Optional[QObject]
      Its parent, or None; Qt reads nothing of it.

    Returns
    -------

    Tuple[int, int]
      '(margin, spacing)', as Qt writes them through its 'int *margin'
      and 'int *spacing'. A class of a program writing 'layoutInfo' anew
      gives them back so.
    """
    domCheckWhole(layout, 'layoutInfo')
    #  void QAbstractFormBuilder::layoutInfo(DomLayout *layout, QObject
    #      *parent, int *margin, int *spacing)
    margin = ctypes.c_int()
    spacing = ctypes.c_int()
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder10layoutInfoEP9DomLayoutP7QObj'
        'ectPiS4_',
        self._lentAddressOf(layout), self._lentAddressOf(parent),
        ctypes.addressof(margin), ctypes.addressof(spacing),
    )
    return margin.value, spacing.value

  @overload(QWidget, DomWidget, QWidget)
  @overload(QWidget, DomWidget, NoneType)
  def saveExtraInfo(
      self,
      widget: QWidget,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::saveExtraInfo(QWidget
    *widget, DomWidget *ui_widget, DomWidget *ui_parentWidget)': writes
    into 'ui_widget' what 'widget', a list, tree, table, combo box, button
    or item view, holds beside its properties, its items or columns.

    Parameters
    ----------

    widget : QWidget
      The widget, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveExtraInfo')
    #  void QAbstractFormBuilder::saveExtraInfo(QWidget *widget, DomWidget
    #      *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder13saveExtraInfoEP7QWidgetP9Dom'
        'WidgetS3_',
        self._lentAddressOf(widget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(DomUI, QWidget)
  def saveDom(self, ui: DomUI, widget: QWidget) -> None:
    """
    Calls Qt's own 'void QAbstractFormBuilder::saveDom(DomUI *ui, QWidget
    *widget)': writes into the form 'ui' what 'save' writes beside the
    widgets: the name of the window, the connections, the widgets of no
    class of Qt, the order of the Tab key, the resources and the groups
    of buttons, each as the functions of those names give it.

    Parameters
    ----------

    ui : DomUI
      The form, which Qt writes into.

    widget : QWidget
      The window, which stays the program's own.

    Qt deletes each part of the form it writes anew, and leaves those it
    has nothing for: the cute objects of the deleted ones are emptied
    (2026-12-24, the ledger's P280).
    """
    domCheckWhole(ui, 'saveDom')
    parts = (
        'Connections', 'CustomWidgets', 'TabStops', 'Resources',
        'ButtonGroups')
    asked = 'ritual_cute_dom_u_i_element%s'
    before = [ui.uglySide.call(asked % part) for part in parts]
    try:
      #  void QAbstractFormBuilder::saveDom(DomUI *ui, QWidget *widget)
      self.uglySide.call(
          'ritual_own_ZN20QAbstractFormBuilder7saveDomEP5DomUIP7QWidget',
          self._lentAddressOf(ui), self._lentAddressOf(widget),
      )
    finally:
      for part, address in zip(parts, before):
        if ui.uglySide.call(asked % part) != address:
          domEmpty(ui, (part,), 'replaced by \'saveDom\'')

  @overload(QAction)
  def createActionRefDom(self, action: QAction) -> DomActionRef:
    """
    Calls Qt's own 'DomActionRef *QAbstractFormBuilder::createActionRefDom(
    QAction *action)': the element naming 'action' where a menu, a tool
    bar or a widget holds it.

    Parameters
    ----------

    action : QAction
      The action, which stays the program's own.

    Returns
    -------

    DomActionRef
      A new DomActionRef, which Python owns.
    """
    #  DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction
    #      *action)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder18createActionRefDomEP7QAction',
        self._lentAddressOf(action),
    )
    from . import DomActionRef
    return DomActionRef._cuteOwning(address)

  @overload(QWidget, DomWidget, bool)
  @overload(QWidget, NoneType, bool)
  @overload(QWidget, DomWidget)
  @overload(QWidget, NoneType)
  def createDom(
      self,
      widget: QWidget,
      ui_parentWidget: Optional[DomWidget],
      recursive: bool = True,
  ) -> DomWidget:
    """
    Calls Qt's own 'DomWidget *QAbstractFormBuilder::createDom(QWidget
    *widget, DomWidget *ui_parentWidget, bool recursive)': the element of
    the form for 'widget', its properties, and, where 'recursive', its
    layout, its children and its actions, each as 'createDom' gives it.
    'save' asks it for the window, with no 'ui_parentWidget'.

    Parameters
    ----------

    widget : QWidget
      The widget, which stays the program's own.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.

    recursive : bool
      Whether the layout, children and actions go in as well. May be left
      out, as in Qt: it is then True.

    Returns
    -------

    DomWidget
      A new DomWidget, which Python owns.
    """
    domCheckWhole(ui_parentWidget, 'createDom')
    #  DomWidget *QAbstractFormBuilder::createDom(QWidget *widget, DomWidget
    #      *ui_parentWidget, bool recursive)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP7QWidgetP9DomWidge'
        'tb',
        self._lentAddressOf(widget), self._lentAddressOf(ui_parentWidget),
        recursive,
    )
    from . import DomWidget
    return DomWidget._cuteOwning(address)

  @overload(QLayout, DomLayout, DomWidget)
  @overload(QLayout, DomLayout, NoneType)
  @overload(QLayout, NoneType, DomWidget)
  @overload(QLayout, NoneType, NoneType)
  def createDom(
      self,
      layout: QLayout,
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> DomLayout:
    """
    Calls Qt's own 'DomLayout *QAbstractFormBuilder::createDom(QLayout
    *layout, DomLayout *ui_layout, DomWidget *ui_parentWidget)': the
    element of the form for 'layout', its properties and its items, each
    as 'createDom' of a QLayoutItem gives it.

    Parameters
    ----------

    layout : QLayout
      The layout, which stays the program's own.

    ui_layout : Optional[DomLayout]
      The element of the layout it is in, or None; Qt reads nothing of it.

    ui_parentWidget : Optional[DomWidget]
      The element of the widget it is on, or None.

    Returns
    -------

    DomLayout
      A new DomLayout, which Python owns.
    """
    domCheckWhole(ui_layout, 'createDom')
    domCheckWhole(ui_parentWidget, 'createDom')
    #  DomLayout *QAbstractFormBuilder::createDom(QLayout *layout, DomLayout
    #      *ui_layout, DomWidget *ui_parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP7QLayoutP9DomLayou'
        'tP9DomWidget',
        self._lentAddressOf(layout), self._lentAddressOf(ui_layout),
        self._lentAddressOf(ui_parentWidget),
    )
    from . import DomLayout
    return DomLayout._cuteOwning(address)

  @overload(QSpacerItem, DomLayout, DomWidget)
  @overload(QSpacerItem, DomLayout, NoneType)
  @overload(QSpacerItem, NoneType, DomWidget)
  @overload(QSpacerItem, NoneType, NoneType)
  def createDom(
      self,
      spacer: QSpacerItem,
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> DomSpacer:
    """
    Calls Qt's own 'DomSpacer *QAbstractFormBuilder::createDom(QSpacerItem
    *spacer, DomLayout *ui_layout, DomWidget *ui_parentWidget)': the
    element of the form for 'spacer', its size, its kind and its way.

    Parameters
    ----------

    spacer : QSpacerItem
      The spacer, which stays where it is.

    ui_layout : Optional[DomLayout]
      The element of its layout, or None; Qt reads nothing of it.

    ui_parentWidget : Optional[DomWidget]
      The element of its widget, or None; Qt reads nothing of it.

    Returns
    -------

    DomSpacer
      A new DomSpacer, which Python owns.
    """
    domCheckWhole(ui_layout, 'createDom')
    domCheckWhole(ui_parentWidget, 'createDom')
    #  DomSpacer *QAbstractFormBuilder::createDom(QSpacerItem *spacer,
    #      DomLayout *ui_layout, DomWidget *ui_parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP11QSpacerItemP9Dom'
        'LayoutP9DomWidget',
        self._lentAddressOf(spacer), self._lentAddressOf(ui_layout),
        self._lentAddressOf(ui_parentWidget),
    )
    from . import DomSpacer
    return DomSpacer._cuteOwning(address)

  @overload(QLayoutItem, DomLayout, DomWidget)
  @overload(QLayoutItem, DomLayout, NoneType)
  @overload(QLayoutItem, NoneType, DomWidget)
  @overload(QLayoutItem, NoneType, NoneType)
  def createDom(
      self,
      item: QLayoutItem,
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> DomLayoutItem:
    """
    Calls Qt's own 'DomLayoutItem *QAbstractFormBuilder::createDom(
    QLayoutItem *item, DomLayout *ui_layout, DomWidget *ui_parentWidget)':
    the element of the form for an item of a layout, holding the one
    'createDom' gives for its widget, its layout or its spacer.

    Parameters
    ----------

    item : QLayoutItem
      The item, which stays where it is.

    ui_layout : Optional[DomLayout]
      The element of its layout, or None.

    ui_parentWidget : Optional[DomWidget]
      The element of the widget of its layout, or None.

    Returns
    -------

    DomLayoutItem
      A new DomLayoutItem, which Python owns.
    """
    domCheckWhole(ui_layout, 'createDom')
    domCheckWhole(ui_parentWidget, 'createDom')
    #  DomLayoutItem *QAbstractFormBuilder::createDom(QLayoutItem *item,
    #      DomLayout *ui_layout, DomWidget *ui_parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP11QLayoutItemP9Dom'
        'LayoutP9DomWidget',
        self._lentAddressOf(item), self._lentAddressOf(ui_layout),
        self._lentAddressOf(ui_parentWidget),
    )
    from . import DomLayoutItem
    return DomLayoutItem._cuteOwning(address)

  @overload(QAction)
  def createDom(self, action: QAction) -> Optional[DomAction]:
    """
    Calls Qt's own 'DomAction *QAbstractFormBuilder::createDom(QAction
    *action)': the element of the form for 'action' and its properties.

    Parameters
    ----------

    action : QAction
      The action, which stays the program's own.

    Returns
    -------

    Optional[DomAction]
      A new DomAction, which Python owns. None for a separator, and for
      the action of a menu.
    """
    #  DomAction *QAbstractFormBuilder::createDom(QAction *action)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP7QAction',
        self._lentAddressOf(action),
    )
    if not address:
      return None
    from . import DomAction
    return DomAction._cuteOwning(address)

  @overload(QActionGroup)
  def createDom(self, actionGroup: QActionGroup) -> DomActionGroup:
    """
    Calls Qt's own 'DomActionGroup *QAbstractFormBuilder::createDom(
    QActionGroup *actionGroup)': the element of the form for the group,
    its properties and its actions.

    Parameters
    ----------

    actionGroup : QActionGroup
      The group, which stays the program's own.

    Returns
    -------

    DomActionGroup
      A new DomActionGroup, which Python owns.
    """
    #  DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup
    #      *actionGroup)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder9createDomEP12QActionGroup',
        self._lentAddressOf(actionGroup),
    )
    from . import DomActionGroup
    return DomActionGroup._cuteOwning(address)

  @overload(QButtonGroup)
  def createDom(self, buttonGroup: QButtonGroup) -> Optional[DomButtonGroup]:
    """
    Calls Qt's 'DomButtonGroup *QAbstractFormBuilder::createDom(
    QButtonGroup *buttonGroup)', which Qt calls itself only as
    'saveButtonGroups' does: the element of the form for the group and
    its properties.

    Parameters
    ----------

    buttonGroup : QButtonGroup
      The group, which stays the program's own.

    Returns
    -------

    Optional[DomButtonGroup]
      A new DomButtonGroup, which Python owns. None for a group with no
      button.
    """
    #  DomButtonGroup *QAbstractFormBuilder::createDom(QButtonGroup
    #      *buttonGroup)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_createDom_button_group',
        self._lentAddressOf(buttonGroup),
    )
    if not address:
      return None
    from . import DomButtonGroup
    return DomButtonGroup._cuteOwning(address)

  def saveConnections(self) -> Optional[DomConnections]:
    """
    Calls Qt's own 'DomConnections *QAbstractFormBuilder::saveConnections()':
    the connections 'save' writes, none here.

    Returns
    -------

    Optional[DomConnections]
      A new DomConnections, empty, which Python owns. None where Qt gave
      none.
    """
    #  DomConnections *QAbstractFormBuilder::saveConnections()
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder15saveConnectionsEv')
    if not address:
      return None
    from . import DomConnections
    return DomConnections._cuteOwning(address)

  def saveCustomWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Calls Qt's own 'DomCustomWidgets
    *QAbstractFormBuilder::saveCustomWidgets()': the widgets of no class
    of Qt 'save' writes, which is None here.

    Returns
    -------

    Optional[DomCustomWidgets]
      A new DomCustomWidgets, which Python owns, or None, as Qt gives.
    """
    #  DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder17saveCustomWidgetsEv')
    if not address:
      return None
    from . import DomCustomWidgets
    return DomCustomWidgets._cuteOwning(address)

  def saveTabStops(self) -> Optional[DomTabStops]:
    """
    Calls Qt's own 'DomTabStops *QAbstractFormBuilder::saveTabStops()': the
    order of the Tab key 'save' writes, which is None here.

    Returns
    -------

    Optional[DomTabStops]
      A new DomTabStops, which Python owns, or None, as Qt gives.
    """
    #  DomTabStops *QAbstractFormBuilder::saveTabStops()
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder12saveTabStopsEv')
    if not address:
      return None
    from . import DomTabStops
    return DomTabStops._cuteOwning(address)

  def saveResources(self) -> Optional[DomResources]:
    """
    Calls Qt's own 'DomResources *QAbstractFormBuilder::saveResources()':
    the resource files 'save' writes, which is None here.

    Returns
    -------

    Optional[DomResources]
      A new DomResources, which Python owns, or None, as Qt gives.
    """
    #  DomResources *QAbstractFormBuilder::saveResources()
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder13saveResourcesEv')
    if not address:
      return None
    from . import DomResources
    return DomResources._cuteOwning(address)

  @overload(QWidget)
  def saveButtonGroups(
      self,
      mainContainer: QWidget,
  ) -> Optional[DomButtonGroups]:
    """
    Calls Qt's 'DomButtonGroups *QAbstractFormBuilder::saveButtonGroups(
    const QWidget *mainContainer)': the groups of buttons that are
    children of the window, each as 'createDom' of a QButtonGroup gives it.

    Parameters
    ----------

    mainContainer : QWidget
      The window, which stays the program's own.

    Returns
    -------

    Optional[DomButtonGroups]
      A new DomButtonGroups, which Python owns. None for a window with no
      child.
    """
    #  DomButtonGroups *QAbstractFormBuilder::saveButtonGroups(const QWidget
    #      *mainContainer)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveButtonGroups',
        self._lentAddressOf(mainContainer),
    )
    if not address:
      return None
    from . import DomButtonGroups
    return DomButtonGroups._cuteOwning(address)

  @overload(QObject)
  def computeProperties(self, obj: QObject) -> List[DomProperty]:
    """
    Calls Qt's own 'QList<DomProperty *>
    QAbstractFormBuilder::computeProperties(QObject *obj)': an element for
    each property of 'obj' that can be written and that 'checkProperty'
    lets through, each as 'createProperty' gives it.

    Parameters
    ----------

    obj : QObject
      The object, which stays the program's own.

    Returns
    -------

    List[DomProperty]
      New DomProperty, which Python owns. A class of a program writing
      'computeProperties' anew gives back such a list, or a tuple, of its
      own; Qt holds them then.
    """
    #  QList<DomProperty *> QAbstractFormBuilder::computeProperties(QObject
    #      *obj)
    listed = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder17computePropertiesEP7QObject',
        self._lentAddressOf(obj),
    )
    try:
      addresses = self._readPropertyList(listed)
    finally:
      Rituals.callFrom(
          'QtDesigner',
          'ritual_cute_q_abstract_form_builder_property_list_delete',
          listed,
      )
    from . import DomProperty
    return [DomProperty._cuteOwning(one) for one in addresses]

  @overload(QObject, str, QVariant)
  def createProperty(
      self,
      obj: QObject,
      propertyName: str,
      value: QVariant,
  ) -> Optional[DomProperty]:
    """
    Calls Qt's own 'DomProperty *QAbstractFormBuilder::createProperty(
    QObject *object, const QString &propertyName, const QVariant &value)':
    the element of the form for the property of that name of 'obj',
    holding 'value'.

    Parameters
    ----------

    obj : QObject
      The object, which stays the program's own.

    propertyName : str
      The name of the property.

    value : QVariant
      Its value, which Qt reads for the call alone.

    Returns
    -------

    Optional[DomProperty]
      A new DomProperty, which Python owns. None where 'checkProperty'
      refuses the name, or Qt writes no value of that kind.
    """
    #  DomProperty *QAbstractFormBuilder::createProperty(QObject *object,
    #      const QString &propertyName, const QVariant &value)
    address = self.uglySide.call(
        'ritual_own_ZN20QAbstractFormBuilder14createPropertyEP7QObjectRK7Q'
        'StringRK8QVariant',
        self._lentAddressOf(obj), propertyName, self._valueOf(value),
    )
    if not address:
      return None
    from . import DomProperty
    return DomProperty._cuteOwning(address)

  @overload(DomWidget, QListWidget, QWidget)
  @overload(DomWidget, QListWidget, NoneType)
  def loadListWidgetExtraInfo(
      self,
      ui_widget: DomWidget,
      listWidget: QListWidget,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadListWidgetExtraInfo(
    DomWidget *ui_widget, QListWidget *listWidget, QWidget
    *parentWidget)': adds to 'listWidget' an item for each 'ui_widget'
    holds. 'loadExtraInfo' calls it for a QListWidget.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    listWidget : QListWidget
      The list, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadListWidgetExtraInfo')
    #  void QAbstractFormBuilder::loadListWidgetExtraInfo(DomWidget
    #      *ui_widget, QListWidget *listWidget, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadListWidgetExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(listWidget),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomWidget, QTreeWidget, QWidget)
  @overload(DomWidget, QTreeWidget, NoneType)
  def loadTreeWidgetExtraInfo(
      self,
      ui_widget: DomWidget,
      treeWidget: QTreeWidget,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadTreeWidgetExtraInfo(
    DomWidget *ui_widget, QTreeWidget *treeWidget, QWidget
    *parentWidget)': sets the columns of 'treeWidget' and adds its items,
    as 'ui_widget' holds them. 'loadExtraInfo' calls it for a QTreeWidget.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    treeWidget : QTreeWidget
      The tree, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadTreeWidgetExtraInfo')
    #  void QAbstractFormBuilder::loadTreeWidgetExtraInfo(DomWidget
    #      *ui_widget, QTreeWidget *treeWidget, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadTreeWidgetExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(treeWidget),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomWidget, QTableWidget, QWidget)
  @overload(DomWidget, QTableWidget, NoneType)
  def loadTableWidgetExtraInfo(
      self,
      ui_widget: DomWidget,
      tableWidget: QTableWidget,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadTableWidgetExtraInfo(
    DomWidget *ui_widget, QTableWidget *tableWidget, QWidget
    *parentWidget)': sets the columns and rows of 'tableWidget' and its
    items, as 'ui_widget' holds them. 'loadExtraInfo' calls it for a
    QTableWidget.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    tableWidget : QTableWidget
      The table, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadTableWidgetExtraInfo')
    #  void QAbstractFormBuilder::loadTableWidgetExtraInfo(DomWidget
    #      *ui_widget, QTableWidget *tableWidget, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadTableWidgetExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(tableWidget),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomWidget, QComboBox, QWidget)
  @overload(DomWidget, QComboBox, NoneType)
  def loadComboBoxExtraInfo(
      self,
      ui_widget: DomWidget,
      comboBox: QComboBox,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadComboBoxExtraInfo(DomWidget
    *ui_widget, QComboBox *comboBox, QWidget *parentWidget)': adds to
    'comboBox' an item for each 'ui_widget' holds. 'loadExtraInfo' calls
    it for a QComboBox.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    comboBox : QComboBox
      The combo box, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadComboBoxExtraInfo')
    #  void QAbstractFormBuilder::loadComboBoxExtraInfo(DomWidget
    #      *ui_widget, QComboBox *comboBox, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadComboBoxExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(comboBox),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomWidget, QAbstractButton, QWidget)
  @overload(DomWidget, QAbstractButton, NoneType)
  def loadButtonExtraInfo(
      self,
      ui_widget: DomWidget,
      button: QAbstractButton,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadButtonExtraInfo(const
    DomWidget *ui_widget, QAbstractButton *button, QWidget
    *parentWidget)': puts 'button' in the group of buttons 'ui_widget'
    names, made at the first button of it. 'loadExtraInfo' calls it for a
    button.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    button : QAbstractButton
      The button, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadButtonExtraInfo')
    #  void QAbstractFormBuilder::loadButtonExtraInfo(const DomWidget
    #      *ui_widget, QAbstractButton *button, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadButtonExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(button),
        self._lentAddressOf(parentWidget),
    )

  @overload(DomWidget, QAbstractItemView, QWidget)
  @overload(DomWidget, QAbstractItemView, NoneType)
  def loadItemViewExtraInfo(
      self,
      ui_widget: DomWidget,
      itemView: QAbstractItemView,
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::loadItemViewExtraInfo(DomWidget
    *ui_widget, QAbstractItemView *itemView, QWidget *parentWidget)': sets
    the headers of 'itemView', a QTreeView or a QTableView, as 'ui_widget'
    holds them. 'loadExtraInfo' calls it for an item view.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    itemView : QAbstractItemView
      The view, which stays the program's own.

    parentWidget : Optional[QWidget]
      Its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'loadItemViewExtraInfo')
    #  void QAbstractFormBuilder::loadItemViewExtraInfo(DomWidget
    #      *ui_widget, QAbstractItemView *itemView, QWidget *parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_loadItemViewExtraInfo',
        self._lentAddressOf(ui_widget), self._lentAddressOf(itemView),
        self._lentAddressOf(parentWidget),
    )

  @overload(QListWidget, DomWidget, DomWidget)
  @overload(QListWidget, DomWidget, NoneType)
  def saveListWidgetExtraInfo(
      self,
      widget: QListWidget,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveListWidgetExtraInfo(
    QListWidget *widget, DomWidget *ui_widget, DomWidget
    *ui_parentWidget)': adds to 'ui_widget' an element for each item of
    'widget'. 'saveExtraInfo' calls it for a QListWidget.

    Parameters
    ----------

    widget : QListWidget
      The list, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveListWidgetExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveListWidgetExtraInfo')
    #  void QAbstractFormBuilder::saveListWidgetExtraInfo(QListWidget
    #      *widget, DomWidget *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveListWidgetExtraInfo',
        self._lentAddressOf(widget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QTreeWidget, DomWidget, DomWidget)
  @overload(QTreeWidget, DomWidget, NoneType)
  def saveTreeWidgetExtraInfo(
      self,
      treeWidget: QTreeWidget,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveTreeWidgetExtraInfo(
    QTreeWidget *treeWidget, DomWidget *ui_widget, DomWidget
    *ui_parentWidget)': writes into 'ui_widget' the columns and items of
    'treeWidget'. 'saveExtraInfo' calls it for a QTreeWidget.

    Parameters
    ----------

    treeWidget : QTreeWidget
      The tree, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveTreeWidgetExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveTreeWidgetExtraInfo')
    #  void QAbstractFormBuilder::saveTreeWidgetExtraInfo(QTreeWidget
    #      *treeWidget, DomWidget *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveTreeWidgetExtraInfo',
        self._lentAddressOf(treeWidget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QTableWidget, DomWidget, DomWidget)
  @overload(QTableWidget, DomWidget, NoneType)
  def saveTableWidgetExtraInfo(
      self,
      tablWidget: QTableWidget,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveTableWidgetExtraInfo(
    QTableWidget *tablWidget, DomWidget *ui_widget, DomWidget
    *ui_parentWidget)': writes into 'ui_widget' the columns, rows and
    items of the table. 'saveExtraInfo' calls it for a QTableWidget.

    Parameters
    ----------

    tablWidget : QTableWidget
      The table, which stays the program's own. Qt spells it so.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveTableWidgetExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveTableWidgetExtraInfo')
    #  void QAbstractFormBuilder::saveTableWidgetExtraInfo(QTableWidget
    #      *tablWidget, DomWidget *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveTableWidgetExtraInfo',
        self._lentAddressOf(tablWidget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QComboBox, DomWidget, DomWidget)
  @overload(QComboBox, DomWidget, NoneType)
  def saveComboBoxExtraInfo(
      self,
      widget: QComboBox,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveComboBoxExtraInfo(QComboBox
    *widget, DomWidget *ui_widget, DomWidget *ui_parentWidget)': adds to
    'ui_widget' an element for each item of 'widget'. 'saveExtraInfo'
    calls it for a QComboBox.

    Parameters
    ----------

    widget : QComboBox
      The combo box, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveComboBoxExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveComboBoxExtraInfo')
    #  void QAbstractFormBuilder::saveComboBoxExtraInfo(QComboBox *widget,
    #      DomWidget *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveComboBoxExtraInfo',
        self._lentAddressOf(widget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QAbstractButton, DomWidget, DomWidget)
  @overload(QAbstractButton, DomWidget, NoneType)
  def saveButtonExtraInfo(
      self,
      widget: QAbstractButton,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveButtonExtraInfo(const
    QAbstractButton *widget, DomWidget *ui_widget, DomWidget
    *ui_parentWidget)': adds to 'ui_widget' the name of the group of
    buttons 'widget' is in, where it is in one. 'saveExtraInfo' calls it
    for a button.

    Parameters
    ----------

    widget : QAbstractButton
      The button, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveButtonExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveButtonExtraInfo')
    #  void QAbstractFormBuilder::saveButtonExtraInfo(const QAbstractButton
    #      *widget, DomWidget *ui_widget, DomWidget *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveButtonExtraInfo',
        self._lentAddressOf(widget), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QAbstractItemView, DomWidget, DomWidget)
  @overload(QAbstractItemView, DomWidget, NoneType)
  def saveItemViewExtraInfo(
      self,
      itemView: QAbstractItemView,
      ui_widget: DomWidget,
      ui_parentWidget: Optional[DomWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::saveItemViewExtraInfo(const
    QAbstractItemView *itemView, DomWidget *ui_widget, DomWidget
    *ui_parentWidget)': adds to 'ui_widget' the properties of the headers
    of 'itemView', a QTreeView or a QTableView, each as
    'computeProperties' gives it. 'saveExtraInfo' calls it for an item
    view.

    Parameters
    ----------

    itemView : QAbstractItemView
      The view, which stays the program's own.

    ui_widget : DomWidget
      Its element of the form, which Qt writes into.

    ui_parentWidget : Optional[DomWidget]
      The element of its parent, or None; Qt reads nothing of it.
    """
    domCheckWhole(ui_widget, 'saveItemViewExtraInfo')
    domCheckWhole(ui_parentWidget, 'saveItemViewExtraInfo')
    #  void QAbstractFormBuilder::saveItemViewExtraInfo(const
    #      QAbstractItemView *itemView, DomWidget *ui_widget, DomWidget
    #      *ui_parentWidget)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveItemViewExtraInfo',
        self._lentAddressOf(itemView), self._lentAddressOf(ui_widget),
        self._lentAddressOf(ui_parentWidget),
    )

  @overload(QVariant)
  def saveResource(self, v: QVariant) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *QAbstractFormBuilder::saveResource(const
    QVariant &v) const': the element of the form for an icon or a picture
    'v' holds, read from its file.

    Parameters
    ----------

    v : QVariant
      The value, which Qt reads for the call alone.

    Returns
    -------

    Optional[DomProperty]
      A new DomProperty, which Python owns. None for an empty value, and
      for one that is no icon or picture.
    """
    #  DomProperty *QAbstractFormBuilder::saveResource(const QVariant &v)
    #      const
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveResource',
        self._valueOf(v),
    )
    if not address:
      return None
    from . import DomProperty
    return DomProperty._cuteOwning(address)

  @overload(str, QVariant)
  def saveText(
      self,
      attributeName: str,
      v: QVariant,
  ) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *QAbstractFormBuilder::saveText(const QString
    &attributeName, const QVariant &v) const': the element of the form for
    a text 'v' holds, under the name 'attributeName'.

    Parameters
    ----------

    attributeName : str
      The name the element goes by.

    v : QVariant
      The value, which Qt reads for the call alone.

    Returns
    -------

    Optional[DomProperty]
      A new DomProperty, which Python owns. None for an empty value, and
      for one that is no text.
    """
    #  DomProperty *QAbstractFormBuilder::saveText(const QString
    #      &attributeName, const QVariant &v) const
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveText',
        attributeName, self._valueOf(v),
    )
    if not address:
      return None
    from . import DomProperty
    return DomProperty._cuteOwning(address)

  @overload(QMetaObject, DomProperty)
  def toVariant(self, meta: QMetaObject, property: DomProperty) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractFormBuilder::toVariant(const QMetaObject
    *meta, DomProperty *property)': the value 'property' holds, a member
    of an enum or flags named as 'meta' knows them.

    Parameters
    ----------

    meta : QMetaObject
      The meta object of the class the property is of, as 'metaObject'
      gives it, which Qt reads for the call alone.

    property : DomProperty
      The element of the form, which Qt reads for the call alone.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
      Empty for a kind of value Qt does not read.
    """
    domCheckWhole(property, 'toVariant')
    #  QVariant QAbstractFormBuilder::toVariant(const QMetaObject *meta,
    #      DomProperty *property)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_toVariant',
        self._lentAddressOf(meta), self._lentAddressOf(property),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QPalette, QPalette.ColorGroup, DomColorGroup)
  def setupColorGroup(
      self,
      palette: QPalette,
      colorGroup: QPalette.ColorGroup,
      group: DomColorGroup,
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setupColorGroup(QPalette
    &palette, QPalette::ColorGroup colorGroup, DomColorGroup *group)':
    sets the colors and brushes of 'colorGroup' of 'palette', as 'group'
    holds them.

    Parameters
    ----------

    palette : QPalette
      The palette, which Qt changes: it is the program's own.

    colorGroup : QPalette.ColorGroup
      The group of colors to set.

    group : DomColorGroup
      The element of the form, which Qt reads for the call alone.
    """
    domCheckWhole(group, 'setupColorGroup')
    #  void QAbstractFormBuilder::setupColorGroup(QPalette &palette,
    #      QPalette::ColorGroup colorGroup, DomColorGroup *group)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_setupColorGroup',
        self._valueOf(palette), colorGroup.value,
        self._lentAddressOf(group),
    )

  @overload(QPalette)
  def saveColorGroup(self, palette: QPalette) -> DomColorGroup:
    """
    Calls Qt's 'DomColorGroup *QAbstractFormBuilder::saveColorGroup(const
    QPalette &palette)': the element of the form for the colors and
    brushes of the group of colors 'palette' stands at.

    Parameters
    ----------

    palette : QPalette
      The palette, which Qt reads for the call alone.

    Returns
    -------

    DomColorGroup
      A new DomColorGroup, which Python owns.
    """
    #  DomColorGroup *QAbstractFormBuilder::saveColorGroup(const QPalette
    #      &palette)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveColorGroup',
        self._valueOf(palette),
    )
    from . import DomColorGroup
    return DomColorGroup._cuteOwning(address)

  @overload(DomBrush)
  def setupBrush(self, brush: DomBrush) -> QBrush:
    """
    Calls Qt's 'QBrush QAbstractFormBuilder::setupBrush(DomBrush *brush)':
    the brush 'brush' tells of, a color, a gradient or a texture.

    Parameters
    ----------

    brush : DomBrush
      The element of the form, which Qt reads for the call alone.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    domCheckWhole(brush, 'setupBrush')
    #  QBrush QAbstractFormBuilder::setupBrush(DomBrush *brush)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_setupBrush',
        self._lentAddressOf(brush),
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  @overload(QBrush)
  def saveBrush(self, brush: QBrush) -> DomBrush:
    """
    Calls Qt's 'DomBrush *QAbstractFormBuilder::saveBrush(const QBrush
    &brush)': the element of the form for 'brush'.

    Parameters
    ----------

    brush : QBrush
      The brush, which Qt reads for the call alone.

    Returns
    -------

    DomBrush
      A new DomBrush, which Python owns.
    """
    #  DomBrush *QAbstractFormBuilder::saveBrush(const QBrush &brush)
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_saveBrush',
        self._valueOf(brush),
    )
    from . import DomBrush
    return DomBrush._cuteOwning(address)

  @overload(DomUI)
  def initialize(self, ui: DomUI) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::initialize(const DomUI *ui)':
    learns of the widgets of no class of Qt and the groups of buttons of
    the form 'ui', as 'create' of a DomUI does before it makes the
    window; for a program that makes a widget of a part of a form alone,
    by 'create' of a DomWidget.

    Parameters
    ----------

    ui : DomUI
      The form, which Qt reads for the call alone.
    """
    domCheckWhole(ui, 'initialize')
    #  void QAbstractFormBuilder::initialize(const DomUI *ui)
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_initialize',
        self._lentAddressOf(ui),
    )

  @overload(DomProperty, tuple)
  def setIconProperty(
      self,
      property: DomProperty,
      iconPaths: Tuple[str, str],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setIconProperty(DomProperty &,
    const IconPaths &) const': has 'property' hold an icon of the file
    named first in 'iconPaths', in the place of what it held, which Qt
    deletes: the cute objects of that are emptied first.

    Parameters
    ----------

    property : DomProperty
      The element of the form, which Qt writes into.

    iconPaths : Tuple[str, str]
      The path of the file, and the path of the resource file holding it,
      as Qt's 'IconPaths', a 'std::pair' of two QString.

    Raises
    ------

    TypeError
      'iconPaths' holds other than two 'str'.
    """
    domCheckWhole(property, 'setIconProperty')
    #  void QAbstractFormBuilder::setIconProperty(DomProperty &, const
    #      IconPaths &) const
    iconPath, qrcPath = self._checkIconPaths('setIconProperty', iconPaths)
    domEmpty(property, property.__dom_elements__,
             "replaced by 'setIconProperty'")
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_setIconProperty',
        self._lentAddressOf(property), iconPath, qrcPath,
    )

  @overload(DomProperty, tuple)
  def setPixmapProperty(
      self,
      property: DomProperty,
      iconPaths: Tuple[str, str],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setPixmapProperty(DomProperty &,
    const IconPaths &) const': has 'property' hold a picture of the file
    named first in 'iconPaths', or of its resource file, in the place of
    what it held, which Qt deletes: the cute objects of that are emptied
    first.

    Parameters
    ----------

    property : DomProperty
      The element of the form, which Qt writes into.

    iconPaths : Tuple[str, str]
      The path of the file, and the path of the resource file holding it,
      as Qt's 'IconPaths', a 'std::pair' of two QString.

    Raises
    ------

    TypeError
      'iconPaths' holds other than two 'str'.
    """
    domCheckWhole(property, 'setPixmapProperty')
    #  void QAbstractFormBuilder::setPixmapProperty(DomProperty &, const
    #      IconPaths &) const
    iconPath, qrcPath = self._checkIconPaths('setPixmapProperty', iconPaths)
    domEmpty(property, property.__dom_elements__,
             "replaced by 'setPixmapProperty'")
    self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_setPixmapProperty',
        self._lentAddressOf(property), iconPath, qrcPath,
    )

  @staticmethod
  def _checkIconPaths(function: str, iconPaths: tuple) -> Tuple[str, str]:
    """
    Gives the two texts of a pair of paths, as Qt's 'IconPaths' holds
    them, for 'setIconProperty' and 'setPixmapProperty'.

    Raises
    ------

    TypeError
      'iconPaths' holds other than two 'str'.
    """
    if len(iconPaths) != 2 or not all(
        isinstance(one, str) for one in iconPaths):
      infoSpec = """'QAbstractFormBuilder.%s' takes the paths as a tuple of
      two 'str', the file and the resource file, as Qt's 'IconPaths'."""
      raise TypeError(' '.join((infoSpec % function).split()))
    return iconPaths[0], iconPaths[1]

  @staticmethod
  def _readPropertyList(listed: int) -> List[int]:
    """Gives the address of each DomProperty of a C++ QList<DomProperty *>
    at 'listed', in its order."""
    count = Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_abstract_form_builder_property_list_count',
        listed,
    )
    return [
        Rituals.callFrom(
            'QtDesigner',
            'ritual_cute_q_abstract_form_builder_property_list_at',
            listed, place)
        for place in range(count)
    ]

  @staticmethod
  def _checkProperties(function: str, properties: Sequence[Any]) -> list:
    """
    Gives the DomProperty of a list or tuple as a list, each checked: Qt
    reads each without looking.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    """
    from . import DomProperty
    items = [*properties]
    for item in items:
      if not isinstance(item, DomProperty):
        infoSpec = """'QAbstractFormBuilder.%s' takes a list of
        DomProperty, and was handed a '%s' in it."""
        info = infoSpec % (function, type(item).__name__)
        raise TypeError(' '.join(info.split()))
    return items

  @classmethod
  def _makePropertyList(cls, function: str,
                        properties: Sequence[Any]) -> int:
    """
    Gives the address of a new C++ QList<DomProperty *> of the addresses
    of the DomProperty in 'properties', each checked by
    '_checkProperties', which stay as they are. Deleted by
    'ritual_cute_q_abstract_form_builder_property_list_delete'.
    """
    items = cls._checkProperties(function, properties)
    addresses = [cls._lentAddressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_abstract_form_builder_property_list_new',
        ctypes.addressof(array), len(addresses),
    )

  @overload(QResourceBuilder)
  @overload(NoneType)
  def setResourceBuilder(self, builder: Optional[QResourceBuilder]) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setResourceBuilder(
    QResourceBuilder *builder)', written by hand on 2026-12-21: the form
    builder reads and writes the icons and pictures of a form with
    'builder' from here on. Qt deletes the one it held, whose use ends
    (RuntimeError from here on), and owns 'builder', which the form
    builder holds, so that what a class of the program wrote anew in it
    is there as Qt calls it. Handed the one it holds, Qt does nothing.

    Parameters
    ----------

    builder : QResourceBuilder
      The program's own: a new one, or one no form builder holds.

    Raises
    ------

    TypeError
      'builder' is None: Qt reads the one it holds without looking.

    ValueError
      'builder' is not the program's own: a form builder holds it, which
      deletes it as it goes or as it is handed another.
    """
    #  void QAbstractFormBuilder::setResourceBuilder(QResourceBuilder
    #      *builder)
    from . import QResourceBuilder
    self._setBuilder('setResourceBuilder', builder, QResourceBuilder)
    self.__resource_builder_held__ = builder

  def resourceBuilder(self) -> QResourceBuilder:
    """
    Calls Qt's 'QResourceBuilder *QAbstractFormBuilder::resourceBuilder()
    const', written by hand on 2026-12-21: what the form builder reads and
    writes the icons and pictures of a form with. The one a program handed
    it by 'setResourceBuilder' comes back as itself; else the one Qt made
    with the form builder, which Qt owns, and deletes as another takes its
    place.
    """
    #  QResourceBuilder *QAbstractFormBuilder::resourceBuilder() const
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_resourceBuilder')
    from . import QResourceBuilder
    return QResourceBuilder._cuteAt(address)

  @overload(QTextBuilder)
  @overload(NoneType)
  def setTextBuilder(self, builder: Optional[QTextBuilder]) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setTextBuilder(QTextBuilder
    *builder)', written by hand on 2026-12-21: the form builder reads and
    writes the texts of a form with 'builder' from here on. Qt deletes the
    one it held, whose use ends (RuntimeError from here on), and owns
    'builder', which the form builder holds, so that what a class of the
    program wrote anew in it is there as Qt calls it. Handed the one it
    holds, Qt does nothing.

    Parameters
    ----------

    builder : QTextBuilder
      The program's own: a new one, or one no form builder holds.

    Raises
    ------

    TypeError
      'builder' is None: Qt reads the one it holds without looking.

    ValueError
      'builder' is not the program's own: a form builder holds it, which
      deletes it as it goes or as it is handed another.
    """
    #  void QAbstractFormBuilder::setTextBuilder(QTextBuilder *builder)
    from . import QTextBuilder
    self._setBuilder('setTextBuilder', builder, QTextBuilder)
    self.__text_builder_held__ = builder

  def textBuilder(self) -> QTextBuilder:
    """
    Calls Qt's 'QTextBuilder *QAbstractFormBuilder::textBuilder() const',
    written by hand on 2026-12-21: what the form builder reads and writes
    the texts of a form with. The one a program handed it by
    'setTextBuilder' comes back as itself; else the one Qt made with the
    form builder, which Qt owns, and deletes as another takes its place.
    """
    #  QTextBuilder *QAbstractFormBuilder::textBuilder() const
    address = self.uglySide.call(
        'ritual_cute_q_abstract_form_builder_textBuilder')
    from . import QTextBuilder
    return QTextBuilder._cuteAt(address)

  def _setBuilder(self, function: str, builder: Any, cls: type) -> None:
    """
    Hands Qt the QResourceBuilder or QTextBuilder 'builder' by the setter
    'function', 'setResourceBuilder' or 'setTextBuilder', checked first,
    and ends the use of the cute object of the one Qt deletes for it.
    Written by hand on 2026-12-21.
    """
    name = cls.__name__
    if builder is None:
      infoSpec = """'%s' takes a %s, not None: Qt reads the one it holds
      without looking, at every form it reads or writes."""
      raise TypeError(' '.join((infoSpec % (function, name)).split()))
    stem = 'ritual_cute_q_abstract_form_builder_%s'
    getter = function[3].lower() + function[4:]
    held = self.uglySide.call(stem % getter)
    if builder.uglySide.getAddress() == held:
      return
    if not builder.uglySide.isOwned():
      infoSpec = """'%s' takes a %s that is the program's own, as a new
      one. This one a form builder holds, which deletes it as it goes or
      as it is handed another: handed to this one too, it would be
      deleted twice."""
      raise ValueError(' '.join((infoSpec % (function, name)).split()))
    old = Ugly.sideAt(held)
    self.uglySide.call(stem % function, self._addressOf(builder))
    if isinstance(old, cls) and not old.uglySide.isEmptied():
      reason = """Qt deleted it: '%s' of the form builder holding it was
      handed another""" % function
      old._endLoan(' '.join(reason.split()))

  #  The functions C++ calls in the place of a function of the program,
  #  each named in '__virtual_turns__', written by hand on 2026-12-21.

  def _lendProperties(self, o: Optional[QObject], properties: int) -> None:
    """
    Calls the 'applyProperties' a class of the program wrote, where Qt
    calls its own, with the DomProperty Qt hands it in a QList, as a list
    of Python: each is lent for the call alone, as Qt deletes them with
    the form it read when 'load' ends. What the program keeps of them ends
    with the call; see '_dom_children.domEndLent'.
    """
    from . import DomProperty
    lent = [
        domLend(DomProperty, one)
        for one in self._readPropertyList(properties)
    ]
    try:
      self._askVirtual('applyProperties', o, lent)
    finally:
      domEndLent(lent, 'applyProperties')

  def _handWidgetDom(
      self,
      widget: Optional[QWidget],
      ui_parentWidget: Optional[DomWidget],
      recursive: bool,
  ) -> Optional[int]:
    """
    Calls the 'createDom' a class of the program wrote, where Qt asks for
    the DomWidget of a QWidget, and gives Qt what it gave; see
    '_dom_children.domHandBack'. None is refused for the window 'save'
    writes, which comes with no 'ui_parentWidget': Qt reads it without
    looking.
    """
    from . import DomWidget
    given = self._askVirtual('createDom', widget, ui_parentWidget, recursive)
    return domHandBack(
        'createDom', given, DomWidget, ui_parentWidget is None)

  def _handLayoutDom(
      self,
      layout: Optional[QLayout],
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> Optional[int]:
    """Calls the 'createDom' a class of the program wrote, where Qt asks
    for the DomLayout of a QLayout, and gives Qt what it gave; see
    '_dom_children.domHandBack'."""
    from . import DomLayout
    given = self._askVirtual('createDom', layout, ui_layout, ui_parentWidget)
    return domHandBack('createDom', given, DomLayout, False)

  def _handLayoutItemDom(
      self,
      item: Optional[int],
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> Optional[int]:
    """
    Calls the 'createDom' a class of the program wrote, where Qt asks for
    the DomLayoutItem of a QLayoutItem, and gives Qt what it gave; see
    '_dom_children.domHandBack'. The item is handed as a QLayoutItem and
    no more, as C++ hands it, also where it is a layout or a spacer the
    program made, so that the function written for a QLayoutItem answers
    it, and not one written for a QLayout or a QSpacerItem, which Qt asks
    for apart.
    """
    from ..QtWidgets import QLayoutItem
    from . import DomLayoutItem
    handed = None if not item else QLayoutItem._cuteInside(item, None)
    given = self._askVirtual('createDom', handed, ui_layout, ui_parentWidget)
    return domHandBack('createDom', given, DomLayoutItem, False)

  def _handSpacerDom(
      self,
      spacer: Optional[QSpacerItem],
      ui_layout: Optional[DomLayout],
      ui_parentWidget: Optional[DomWidget],
  ) -> Optional[int]:
    """Calls the 'createDom' a class of the program wrote, where Qt asks
    for the DomSpacer of a QSpacerItem, and gives Qt what it gave; see
    '_dom_children.domHandBack'."""
    from . import DomSpacer
    given = self._askVirtual('createDom', spacer, ui_layout, ui_parentWidget)
    return domHandBack('createDom', given, DomSpacer, False)

  def _handActionDom(self, action: Optional[QAction]) -> Optional[int]:
    """Calls the 'createDom' a class of the program wrote, where Qt asks
    for the DomAction of a QAction, and gives Qt what it gave; see
    '_dom_children.domHandBack'."""
    from . import DomAction
    given = self._askVirtual('createDom', action)
    return domHandBack('createDom', given, DomAction, False)

  def _handActionGroupDom(
      self,
      actionGroup: Optional[QActionGroup],
  ) -> Optional[int]:
    """Calls the 'createDom' a class of the program wrote, where Qt asks
    for the DomActionGroup of a QActionGroup, and gives Qt what it gave;
    see '_dom_children.domHandBack'."""
    from . import DomActionGroup
    given = self._askVirtual('createDom', actionGroup)
    return domHandBack('createDom', given, DomActionGroup, False)

  def _handActionRefDom(self, action: Optional[QAction]) -> Optional[int]:
    """Calls the 'createActionRefDom' a class of the program wrote, and
    gives Qt the DomActionRef it gave; see '_dom_children.domHandBack'."""
    from . import DomActionRef
    given = self._askVirtual('createActionRefDom', action)
    return domHandBack('createActionRefDom', given, DomActionRef, False)

  def _handConnections(self) -> Optional[int]:
    """Calls the 'saveConnections' a class of the program wrote, and
    gives Qt the DomConnections it gave; see
    '_dom_children.domHandBack'."""
    from . import DomConnections
    given = self._askVirtual('saveConnections')
    return domHandBack('saveConnections', given, DomConnections, False)

  def _handCustomWidgets(self) -> Optional[int]:
    """Calls the 'saveCustomWidgets' a class of the program wrote, and
    gives Qt the DomCustomWidgets it gave; see
    '_dom_children.domHandBack'."""
    from . import DomCustomWidgets
    given = self._askVirtual('saveCustomWidgets')
    return domHandBack('saveCustomWidgets', given, DomCustomWidgets, False)

  def _handTabStops(self) -> Optional[int]:
    """Calls the 'saveTabStops' a class of the program wrote, and gives
    Qt the DomTabStops it gave; see '_dom_children.domHandBack'."""
    from . import DomTabStops
    given = self._askVirtual('saveTabStops')
    return domHandBack('saveTabStops', given, DomTabStops, False)

  def _handResources(self) -> Optional[int]:
    """Calls the 'saveResources' a class of the program wrote, and gives
    Qt the DomResources it gave; see '_dom_children.domHandBack'."""
    from . import DomResources
    given = self._askVirtual('saveResources')
    return domHandBack('saveResources', given, DomResources, False)

  def _handProperties(self, obj: Optional[QObject]) -> int:
    """
    Calls the 'computeProperties' a class of the program wrote, and gives
    Qt the address of a new C++ QList<DomProperty *> of the DomProperty
    it gave, a list or a tuple of its own, which C++ copies and deletes;
    see '_dom_children.domHandBackList'.
    """
    from . import DomProperty
    given = self._askVirtual('computeProperties', obj)
    addresses = domHandBackList('computeProperties', given, DomProperty)
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_abstract_form_builder_property_list_new',
        ctypes.addressof(array), len(addresses),
    )

  def _handProperty(
      self,
      obj: Optional[QObject],
      propertyName: str,
      value: QVariant,
  ) -> Optional[int]:
    """Calls the 'createProperty' a class of the program wrote, and gives
    Qt the DomProperty it gave; see '_dom_children.domHandBack'."""
    from . import DomProperty
    given = self._askVirtual('createProperty', obj, propertyName, value)
    return domHandBack('createProperty', given, DomProperty, False)
