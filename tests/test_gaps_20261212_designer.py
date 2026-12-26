"""
TestGaps20261212Designer tests the gap items of group 'designer' covered
by hand on 2026-12-12: 'QDesignerWidgetBoxInterface.Category.widget' and
'addWidget'; 'QDesignerLayoutDecorationExtension.__init__', which refuses
a class of Python leaving 'currentCell' or 'insertWidget' unwritten, and
the two a class of Python writes; the 'simplifySelection' a class
of Python built on QDesignerFormWindowInterface writes; and, for the
items that stay, that a class of Python writing a function naming a
class Qt keeps out of its public API (DomUI, DomWidget, QtResourceSet)
is still refused, but for the functions taking or giving a Dom class,
which are handed to Python since 2026-12-21. They run
against the real target files. Where a check
stands on a ritual or a Cute++ class the target files here do not have
yet (written by hand on 2026-12-12), it is skipped, saying so: the target
file was made before its ritual file, and Summon makes it again.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import re
import sys
import types
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication when
  none is made yet."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _writeEvery(base: type, name: str, written: Dict[str, Any]) -> type:
  """Gives a class of Python built on 'base' that writes every abstract
  method 'base' leaves open, each doing nothing, and the functions of
  'written' as they are."""
  missing = type.__getattribute__(base, '__missing_implementations__')
  names = {one.partition('(')[0] for one in missing}

  def body(space: Any) -> None:
    """Writes the functions into the body of the class."""
    for one in sorted(names - set(written)):

      def nothing(self: Any, *args: Any) -> None:
        """Does nothing."""

      nothing.__name__ = one
      space[one] = nothing
    for one, function in written.items():
      space[one] = function

  return types.new_class(name, (base,), exec_body=body)


class TestGaps20261212Designer(BaseTest):
  """The gap items of QtDesigner of group 'designer'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  #  What 'Rituals' says of a ritual the target files here do not offer:
  #  built before its ritual file changed, its part not installed here,
  #  its target file not built here, or between Qt's own '#if' lines
  #  that do not hold here. Nothing else skips a test.
  __not_here_yet__ = (
      'is not offered by',
      'which is not installed here',
      'was not built here',
      "between Qt's own '#if' lines",
  )

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test, naming the ritual,
    where it stands on a ritual the target files here do not offer, as
    '__not_here_yet__' has it. Any other NotImplementedError, as a
    refusal of a class of Python or a ritual Summon left out, is
    raised."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      if not any(words in said for words in self.__not_here_yet__):
        raise
      found = re.search(r"ritual '(ritual_\w+)'", said)
      if found is None:
        raise
      self.skipTest(
          "needs the ritual '%s' of the next four horsemen run: %s" % (
              found.group(1), said[:160]))

  def _skipIfBuiltBefore(self, stem: str, ritualName: str) -> None:
    """Skips the test, naming the ritual, where the target file of
    QtDesigner was built before the ritual file of 'stem' last changed:
    the Cute++ class it holds, which the ritual 'ritualName' reaches, is
    the one before the hand work of 2026-12-12."""
    #  The times of the files decide, so the test may skip where it need
    #  not, as for a ritual file touched after the build or target files
    #  brought home with an older time; it never passes where it should
    #  not, since a skip passes nothing.
    from cutienator.occult import Rituals
    target = Rituals.getTargetFile('QtDesigner')
    for ritualFile in Rituals.getPartRitualFiles('QtDesigner'):
      if os.path.basename(ritualFile) != '%s.cpp' % stem:
        continue
      if os.path.getmtime(target) < os.path.getmtime(ritualFile):
        self.skipTest(
            "needs the ritual '%s' of the next four horsemen run, with "
            "the Cute++ class of 2026-12-12: '%s' was built before '%s' "
            "last changed" % (ritualName, target, ritualFile))
      return
    self.fail('QtDesigner has no ritual file %s.cpp' % stem)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerWidgetBoxInterface.Category # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_category_add_and_read_widgets(self) -> None:
    """A category holds a copy of each widget added, after the last, and
    gives each back as a QDesignerWidgetBoxInterface.Widget Python
    owns."""
    from cutienator.QtDesigner import QDesignerWidgetBoxInterface
    Category = QDesignerWidgetBoxInterface.Category
    Widget = QDesignerWidgetBoxInterface.Widget
    category = Category('Buttons')
    first = Widget('Push Button', '<ui><widget/></ui>', 'button.png')
    category.addWidget(first)
    category.addWidget(Widget('Tool Button'))
    self.assertEqual(category.widgetCount(), 2)
    found = category.widget(0)
    self.assertIsInstance(found, Widget)
    self.assertIsNot(found, first)
    self.assertEqual(found.name(), 'Push Button')
    self.assertEqual(found.domXml(), '<ui><widget/></ui>')
    self.assertEqual(found.iconName(), 'button.png')
    self.assertEqual(category.widget(1).name(), 'Tool Button')
    #  The category holds a copy: changing the one added changes nothing
    #  in it, and changing the one given back neither.
    first.setName('Changed')
    found.setName('Changed too')
    self.assertEqual(category.widget(0).name(), 'Push Button')
    #  C++ makes a Widget of text where one is taken, as Qt's constructor
    #  is no 'explicit' one.
    category.addWidget('Radio Button')
    self.assertEqual(category.widgetCount(), 3)
    self.assertEqual(category.widget(2).name(), 'Radio Button')
    category.removeWidget(0)
    self.assertEqual(
        [category.widget(index).name() for index in range(2)],
        ['Tool Button', 'Radio Button'])

  def test_category_place_refused_before_cpp(self) -> None:
    """A place the category has no widget at is refused with IndexError,
    for reading and for removing: Qt would read out of its list."""
    from cutienator.QtDesigner import QDesignerWidgetBoxInterface
    Category = QDesignerWidgetBoxInterface.Category
    Widget = QDesignerWidgetBoxInterface.Widget
    empty = Category('Empty')
    for place in (0, -1, 1):
      with self.assertRaises(IndexError):
        empty.widget(place)
      with self.assertRaises(IndexError):
        empty.removeWidget(place)
    held = Category('Held')
    held.addWidget(Widget('Label'))
    for place in (1, -1, 2 ** 31 - 1, -2 ** 31):
      with self.assertRaises(IndexError) as caught:
        held.widget(place)
      self.assertIn('holds 1 widgets', str(caught.exception))
      with self.assertRaises(IndexError):
        held.removeWidget(place)
    self.assertEqual(held.widgetCount(), 1)
    self.assertEqual(held.widget(0).name(), 'Label')

  def test_category_add_widget_refuses_other(self) -> None:
    """'addWidget' takes a Widget, or text C++ makes one of, and nothing
    else; 'widget' takes an int."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtDesigner import QDesignerWidgetBoxInterface
    category = QDesignerWidgetBoxInterface.Category('Other')
    for other in (5, None, QDesignerWidgetBoxInterface.Category('Not')):
      with self.assertRaises(DispatchException):
        category.addWidget(other)
    for other in ('0', None, 0.5):
      with self.assertRaises(DispatchException):
        category.widget(other)
    self.assertEqual(category.widgetCount(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerLayoutDecorationExtension # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _askCurrentCell(extension: Any) -> tuple:
    """What Qt's 'currentCell()' gives, through the C++ object: the row
    and the column of the QPair the ritual makes, which is removed
    after."""
    from cutienator.occult import Rituals
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZNK34QDesignerLayoutDecorationExtension11currentCellEv',
        extension.uglySide.getAddress())
    try:
      pair = (ctypes.c_int * 2).from_address(address)
      return pair[0], pair[1]
    finally:
      Rituals.callFrom(
          'QtDesigner',
          'ritual_drop_QDesignerLayoutDecorationExtension__QPair_int_int',
          address)

  def test_layout_tables(self) -> None:
    """'currentCell' is handed over in the shape of the cute function,
    two numbers given back, and 'insertWidget' with the cell as a pair;
    nothing stays left out."""
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    space = vars(QDesignerLayoutDecorationExtension)
    self.assertNotIn('__virtual_left_out__', space)
    self.assertEqual(
        space['__virtual_functions__']['insertWidget'],
        (('_ZN34QDesignerLayoutDecorationExtension12insertWidgetEP7QWidget'
          'RKSt4pairIiiE',
          ('nothing', 'nothing', ''),
          (('address', 'address', 'QtWidgets:QWidget'),
           ('address', 'pair', 'int|int'))),))
    self.assertEqual(
        space['__virtual_functions__']['currentCell'],
        (('_ZNK34QDesignerLayoutDecorationExtension11currentCellEv',
          ('nothing', 'nothing', ''),
          (('address', 'number given back', 'int'),
           ('address', 'number given back', 'int'))),))

  def test_layout_made_and_current_cell_written_by_python(self) -> None:
    """A class of Python built on QDesignerLayoutDecorationExtension is
    made, and Qt's 'currentCell()' gives the tuple its 'currentCell'
    gives back; the cute 'currentCell' on it refuses, Qt having none of
    its own."""
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    given = [(3, -4)]  # type: List[Any]

    def currentCell(self: Any) -> Any:
      """The cell 'given' holds."""
      return given[0]

    Extension = _writeEvery(
        QDesignerLayoutDecorationExtension, 'Extension',
        {'currentCell': currentCell,
         'insertWidget': lambda self, widget, cell: None})
    extension = Extension()
    self._orSkip(lambda: extension.uglySide.getAddress())
    self.assertEqual(self._orSkip(
        lambda: self._askCurrentCell(extension)), (3, -4))
    given[0] = (2 ** 31 - 1, -2 ** 31)
    self.assertEqual(self._askCurrentCell(extension), given[0])
    with self.assertRaises(NotImplementedError) as caught:
      QDesignerLayoutDecorationExtension.currentCell(extension)
    self.assertIn('abstract method', str(caught.exception))
    with self.assertRaises(NotImplementedError) as caught:
      QDesignerLayoutDecorationExtension.insertWidget(
          extension, None, (0, 0))
    self.assertIn('abstract method', str(caught.exception))

  def test_layout_current_cell_given_back_wrong(self) -> None:
    """What 'currentCell' gives back other than two ints of C is raised
    where Python called Qt."""
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    given = [(1, 2)]  # type: List[Any]

    def currentCell(self: Any) -> Any:
      """The cell 'given' holds."""
      return given[0]

    Extension = _writeEvery(
        QDesignerLayoutDecorationExtension, 'BadExtension',
        {'currentCell': currentCell,
         'insertWidget': lambda self, widget, cell: None})
    extension = Extension()
    self._orSkip(lambda: extension.uglySide.getAddress())
    for wrong in ((1,), (1, 2, 3), [1, 2], None, 5):
      given[0] = wrong
      with self.assertRaises(TypeError):
        self._askCurrentCell(extension)
    for wrong in ((1.5, 2), (True, 2), (1, '2')):
      given[0] = wrong
      with self.assertRaises(TypeError):
        self._askCurrentCell(extension)
    given[0] = (2 ** 31, 0)
    with self.assertRaises(OverflowError):
      self._askCurrentCell(extension)
    given[0] = (7, 8)
    self.assertEqual(self._askCurrentCell(extension), (7, 8))

  def test_layout_current_cell_left_unwritten(self) -> None:
    """A class that leaves 'currentCell' or 'insertWidget' unwritten is
    refused with worktoy's MissingImplementation when an object of it is
    made, before any C++ object: neither is a worktoy '@abstract', and Qt
    would get the cell (0, 0), and put nothing in, quietly. A class built
    on one that wrote both is made."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    Plain = _writeEvery(
        QDesignerLayoutDecorationExtension, 'PlainExtension', {})
    with self.assertRaises(MissingImplementation) as caught:
      Plain()
    said = str(caught.exception)
    self.assertIn("'PlainExtension'", said)
    self.assertIn("'currentCell'", said)
    self.assertIn("'insertWidget'", said)

    def currentCell(self: Any) -> Any:
      """The first cell."""
      return 0, 0

    def insertWidget(self: Any, widget: Any, cell: Any) -> None:
      """Puts nothing in."""

    for name, function in (('currentCell', currentCell),
                           ('insertWidget', insertWidget)):
      Half = _writeEvery(
          QDesignerLayoutDecorationExtension, 'HalfExtension',
          {name: function})
      with self.assertRaises(MissingImplementation) as caught:
        Half()
      self.assertNotIn("'%s'" % name, str(caught.exception))

    Written = _writeEvery(
        QDesignerLayoutDecorationExtension, 'WrittenExtension',
        {'currentCell': currentCell, 'insertWidget': insertWidget})
    Later = types.new_class('LaterExtension', (Written,))
    #  Made, and the C++ object only at the first use: no ritual yet.
    self.assertIsInstance(Written(), QDesignerLayoutDecorationExtension)
    self.assertIsInstance(Later(), Written)

  def test_layout_insert_widget_written_by_python(self) -> None:
    """Qt's call of 'insertWidget' reaches the one a class of Python
    wrote, with the widget and the cell of Qt's QPair as a tuple; first
    as the Cute++ class calls it, then through the C++ object."""
    from cutienator.occult import Rituals
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    seen = []  # type: List[Any]

    def insertWidget(self: Any, widget: Any, cell: Any) -> None:
      """Notes what it is handed."""
      seen.append((widget, cell))

    def currentCell(self: Any) -> Any:
      """The first cell."""
      return 0, 0

    Extension = _writeEvery(
        QDesignerLayoutDecorationExtension, 'InsertingExtension',
        {'insertWidget': insertWidget, 'currentCell': currentCell})
    extension = Extension()
    address = self._orSkip(lambda: extension.uglySide.getAddress())
    key, gives, takes = vars(QDesignerLayoutDecorationExtension)[
        '__virtual_functions__']['insertWidget'][0]
    call = Extension._getTakenCall(key, 'insertWidget', gives, takes)
    pair = (ctypes.c_int * 2)(3, -4)
    taken = ctypes.c_int(0)
    call(address, None, ctypes.addressof(pair), ctypes.pointer(taken))
    self.assertEqual(taken.value, 1)
    self.assertEqual(seen, [(None, (3, -4))])
    self._orSkip(lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_cute_layout_insert_widget', address, None, 5,
        6))
    self.assertEqual(seen[1:], [(None, (5, 6))])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerFormWindowInterface # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createForm(self, given: List[Any], seen: List[Any]) -> Any:
    """Gives a form window of a class of Python whose
    'simplifySelection' notes the widgets it is handed into 'seen' and
    gives back what 'given' holds, or the widgets less the first."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtDesigner import QDesignerFormWindowInterface
    from cutienator.QtWidgets import QApplication
    if not isinstance(QCoreApplication.instance(), QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')

    def simplifySelection(self: Any, widgets: Any) -> Any:
      """Notes the widgets, and gives back what the test asks for."""
      seen.append([*widgets])
      if given:
        return given[0]
      return [*widgets][1:]

    Form = _writeEvery(
        QDesignerFormWindowInterface, 'Form',
        {'simplifySelection': simplifySelection})
    form = Form()
    self._orSkip(lambda: form.uglySide.getAddress())
    return form

  @staticmethod
  def _askSimplify(form: Any, widgets: Any) -> None:
    """Has Qt run 'simplifySelection' of the form on the C++ list."""
    from cutienator.occult import Rituals
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZNK28QDesignerFormWindowInterface17simplifySelectionEP5QLis'
        'tIP7QWidgetE',
        form.uglySide.getAddress(), widgets._valueOf(widgets))

  def test_form_window_tables(self) -> None:
    """'simplifySelection' is handed over, taking and giving a list of
    QWidget; 'resourceSet' and 'setResourceSet' stay left out."""
    from cutienator.QtDesigner import QDesignerFormWindowInterface
    space = vars(QDesignerFormWindowInterface)
    self.assertEqual(sorted(space['__virtual_left_out__']),
                     ['resourceSet', 'setResourceSet'])
    self.assertEqual(
        space['__virtual_functions__']['simplifySelection'],
        (('_ZNK28QDesignerFormWindowInterface17simplifySelectionEP5QListIP'
          '7QWidgetE',
          ('address', 'list', 'QList|QtWidgets:QWidget'),
          (('address', 'list', 'QList|QtWidgets:QWidget'),)),))

  def test_form_window_cursor(self) -> None:
    """'cursor' is an abstract method, which Qt asks of a class of a program
    (2026-12-26, the ledger's P360): C++ waited for that of a QWidget."""
    from cutienator.QtDesigner import QDesignerFormWindowInterface
    from cutienator.occult import Rituals
    self._createForm([], [])
    asked = []  # type: List[Any]
    kind = _writeEvery(
        QDesignerFormWindowInterface, 'Form',
        {'cursor': lambda one: asked.append(one)})
    form = kind()
    self.assertIsNone(Rituals.callFrom(
        'QtDesigner', 'ritual_ZNK28QDesignerFormWindowInterface6cursorEv',
        form.uglySide.getAddress()))
    self.assertEqual(asked, [form])
    with self.assertRaises(NotImplementedError):
      QDesignerFormWindowInterface.cursor(form)

  def test_form_window_simplify_handed_qt_list(self) -> None:
    """Qt hands the 'simplifySelection' of a class of Python its own
    list, as a QList[QWidget]."""
    from cutienator.QtCore import QList
    from cutienator.QtWidgets import QWidget
    seen = []  # type: List[Any]
    form = self._createForm([], seen)
    widgets = [QWidget(), QWidget(), QWidget()]
    held = QList[QWidget](widgets)
    self._askSimplify(form, held)
    self.assertEqual(len(seen), 1)
    self.assertEqual(len(seen[0]), 3)
    for found, widget in zip(seen[0], widgets):
      self.assertIs(found, widget)

  def test_form_window_simplify_gives_back(self) -> None:
    """The list 'simplifySelection' gives back is what Qt's list holds
    after: a QList[QWidget], a list of Python, or the one handed."""
    from cutienator.QtCore import QList
    from cutienator.QtWidgets import QWidget
    self._skipIfBuiltBefore(
        'q_designer_form_window_interface',
        'ritual_ZNK28QDesignerFormWindowInterface17simplifySelectionEP5QLis'
        'tIP7QWidgetE')
    given = []  # type: List[Any]
    seen = []  # type: List[Any]
    form = self._createForm(given, seen)
    first, second, third = QWidget(), QWidget(), QWidget()
    held = QList[QWidget]([first, second, third])
    self._askSimplify(form, held)
    self.assertEqual([*held], [second, third])
    given.append([third])
    self._askSimplify(form, held)
    self.assertEqual([*held], [third])
    given[0] = QList[QWidget]([first, third, second])
    self._askSimplify(form, held)
    self.assertEqual([*held], [first, third, second])
    given[0] = ()
    self._askSimplify(form, held)
    self.assertEqual(len(held), 0)

  def test_form_window_simplify_gives_back_wrong(self) -> None:
    """What 'simplifySelection' gives back other than a list of QWidget
    is raised where Python called Qt, and Qt's list stays."""
    from cutienator.QtCore import QList
    from cutienator.QtWidgets import QWidget
    given = [None]  # type: List[Any]
    seen = []  # type: List[Any]
    form = self._createForm(given, seen)
    widgets = [QWidget(), QWidget()]
    held = QList[QWidget](widgets)
    for wrong in (None, 5, [5], 'text', {QWidget()}):
      given[0] = wrong
      with self.assertRaises(TypeError):
        self._askSimplify(form, held)
      self.assertEqual([*held], widgets)

  def test_form_window_resource_set_refused(self) -> None:
    """A class of Python writing 'setResourceSet' anew is refused: it
    takes a QtResourceSet, which Qt keeps out of its public API."""
    from cutienator.QtDesigner import QDesignerFormWindowInterface

    def setResourceSet(self: Any, resourceSet: Any) -> None:
      """Keeps nothing."""

    Form = _writeEvery(
        QDesignerFormWindowInterface, 'ResourceForm',
        {'setResourceSet': setResourceSet})
    #  A QObject is made right away, so the refusal comes with the call.
    with self.assertRaises(NotImplementedError) as caught:
      Form().uglySide.getAddress()
    self.assertIn("writes 'setResourceSet' anew", str(caught.exception))
    self.assertIn('QtResourceSet', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Functions naming a Dom class # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_form_builder_dom_functions_taken(self) -> None:
    """Since 2026-12-21 a class of Python built on QAbstractFormBuilder
    writing anew a function Qt calls that names a Dom class is made, and
    the function is handed to C++; 'applyProperties' is no stub, and
    nothing is left out."""
    from cutienator.QtDesigner import QAbstractFormBuilder
    self.assertNotIn('__virtual_left_out__', vars(QAbstractFormBuilder))
    for name in ('createConnections', 'applyProperties', 'layoutInfo'):

      def written(self: Any, *args: Any) -> None:
        """Does nothing."""

      Built = _writeEvery(QAbstractFormBuilder, 'Built', {name: written})
      self.assertTrue(Built().uglySide.getAddress())
    from cutienator.QtCore import QObject
    with self.assertRaises(TypeError) as caught:
      QAbstractFormBuilder().applyProperties(QObject(), [None])
    self.assertIn('list of DomProperty', str(caught.exception))

  def test_dom_functions_written_by_python_taken(self) -> None:
    """Since 2026-12-21 a class of Python writing anew a function Qt calls
    that names a Dom class is made, and the function is handed to C++:
    nothing of the kind is left out any more."""
    from cutienator.QtDesigner import (
        QDesignerDnDItemInterface,
        QDesignerExtraInfoExtension, QDesignerFormWindowToolInterface)
    cases = (
        (QDesignerDnDItemInterface, 'domUi'),
        (QDesignerExtraInfoExtension, 'loadWidgetExtraInfo'),
        (QDesignerFormWindowToolInterface, 'saveToDom'),
    )
    for base, name in cases:

      def written(self: Any, *args: Any) -> None:
        """Does nothing."""

      Built = _writeEvery(base, 'Built', {name: written})
      self.assertTrue(Built().uglySide.getAddress())
      self.assertNotIn('__virtual_left_out__', vars(base))
      self.assertIn(name, vars(base)['__virtual_functions__'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The skips of these tests # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_or_skip_skips_only_what_is_not_here_yet(self) -> None:
    """'_orSkip' skips, naming the ritual, only where 'Rituals' says the
    target files here do not offer it; any other NotImplementedError is
    raised as it is."""
    import unittest
    name = 'ritual_ZN34QDesignerLayoutDecorationExtensionC1Ev'
    notHere = (
        "The ritual '%s' is not offered by 'lib.so', which was built "
        "before its ritual file 'x.cpp' last changed." % name,
        "The ritual '%s' calls a function the Qt of this machine does "
        "not have: its ritual file is of QtDesigner, which is not "
        "installed here." % name,
        "The ritual '%s' cannot be called on this machine: the target "
        "file of QtDesigner, 'lib.so', was not built here: why." % name,
        "The ritual '%s' calls a function the Qt of this machine does "
        "not have: its ritual file has it between Qt's own\n      '#if' "
        "lines, which do not hold here, so 'lib.so' does not offer "
        "it." % name,
    )
    for said in notHere:

      def raising() -> None:
        """Raises what 'Rituals' says."""
        raise NotImplementedError(said)

      with self.subTest(said=said[:40]):
        with self.assertRaises(unittest.SkipTest) as caught:
          self._orSkip(raising)
        self.assertIn(name, str(caught.exception))
    other = (
        "'currentCell' cannot be called on this machine: its ritual "
        "'%s' was left out of 'lib.so', because it did not compile. "
        "Every other ritual of its ritual file is there." % name,
        "'InsertingExtension' writes 'insertWidget' anew, which the "
        "ritual '%s' cannot hand on." % name,
        'The ritual file is not offered by anything here.',
    )
    for said in other:

      def raising() -> None:
        """Raises a refusal that is no missing ritual."""
        raise NotImplementedError(said)

      with self.subTest(said=said[:40]):
        with self.assertRaises(NotImplementedError) as caught:
          self._orSkip(raising)
        self.assertEqual(str(caught.exception), said)
