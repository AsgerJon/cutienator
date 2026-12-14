"""
TestGaps20261212Grpc3dcoreQmlWaylandWidgets tests the gap items of group
"grpc_3dcore_qml_wayland_widgets" of tmp/keep/stubs/gap_items_20261212.tsv,
written by hand on 2026-12-12: the iteration of QTreeWidgetItemIterator
by Qt's operators 'operator*()', 'operator++()' and 'operator--()', and
the tree each iterator stands on; 'begin', 'constBegin', 'end',
'constEnd' and '__iter__' of QQmlSA.Binding.Bindings and
QQmlSA.Method.Methods; 'setSubpixel' and 'setTransform' of
QWaylandOutput; and 'onInitialMetadata' and 'onTrailingMetadata', written
anew by a class of a program built on QGrpcInitialMetadataInterceptor and
QGrpcTrailingMetadataInterceptor. For the items that stay (functions Qt
declares and defines nowhere, 'bindingsByLocation' of QQmlSA.PassManager,
taken out on 2026-12-08 with what is out of Qt's public API and taken out
again on 2026-12-12, and the functions Qt calls itself that Qt declares
private or that name a class Qt keeps out of its public API), it checks
they raise saying why. They run against the real target files. Where a
check stands on a ritual written by hand on 2026-12-12, which the target
files here do not have yet, or on a part of Qt not installed here, it is
skipped, saying so: the target file was made before its ritual file, and
Summon makes it again. A ritual the compiler or the linker refused fails
the check, and so does one that stands between Qt's own '#if' lines, as
no ritual written by hand for these does.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import sys
from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  What the tests hold until the process ends: objects Qt may still read.
_KEPT = []  # type: List[Any]

#  What 'Rituals' says when a ritual is not built here yet, the only
#  NotImplementedError '_orSkip' skips on.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
)


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none was made before, as the widgets want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class _FakeUgly:
  """Stands for the Ugly of a cute object in the checks of the hand
  functions that read what C++ gives, noting each ritual it is asked to
  run, and giving the address 'given' for each."""

  def __init__(self, calls: List[Any], given: int) -> None:
    """Notes where the calls go and what each gives."""
    self.calls = calls
    self.given = given

  def call(self, ritualName: str, *args: Any) -> int:
    """Notes the ritual and gives the address it was made with."""
    self.calls.append(('self', ritualName) + args)
    return self.given


class _FakeSide:
  """A stand-in for a cute object, holding a '_FakeUgly' alone."""

  def __init__(self, ugly: _FakeUgly) -> None:
    """Holds the fake Ugly."""
    self.uglySide = ugly


class TestGaps20261212Grpc3dcoreQmlWaylandWidgets(BaseTest):
  """The gap items of group "grpc_3dcore_qml_wayland_widgets"."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a widget and a QObject want."""
    cls.app = _app()

  def _orSkip(self, call: Callable, *rituals: str) -> Any:
    """
    Gives what 'call' gives, or skips the test where it stands on a
    ritual not built here yet, by what Rituals says (see 'NOT_BUILT'):
    its part is not installed here, its target file was not built here,
    or the target file is older than its ritual file ('is not offered
    by'). The skip names 'rituals', the rituals written by hand on
    2026-12-12 the check stands on. A ritual the compiler or the linker
    refused ('was left out of', listed in the part's 'left_out.json')
    fails the test; any other NotImplementedError, as that of a ritual
    no sigil file lists, of one between Qt's own '#if' lines, where none
    of these stands, or of a stub, is raised as it is.
    """
    try:
      return call()
    except NotImplementedError as missing:
      said = str(missing)
      if 'was left out of' in said:
        self.fail('a ritual was refused by the compiler or the linker: '
                  '%s' % said)
      if not any(words in said for words in NOT_BUILT):
        raise
      self.skipTest('not built here yet (%s): %s' % (
          ', '.join(rituals) or 'its part', said[:200]))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTreeWidgetItemIterator
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _tree(self) -> Any:
    """A QTreeWidget holding 'a', with the child 'b', and 'c', each made
    now, and the three items; skipped where the application is no
    QApplication."""
    from cutienator.QtWidgets import QApplication, QTreeWidget
    from cutienator.QtWidgets import QTreeWidgetItem
    if not isinstance(self.app, QApplication):
      self.skipTest('a QTreeWidget needs a QApplication, and another '
                    'application was made before in this run')
    tree = QTreeWidget()
    a = QTreeWidgetItem(tree, ['a'])
    a.uglySide
    b = QTreeWidgetItem(a, ['b'])
    b.uglySide
    c = QTreeWidgetItem(tree, ['c'])
    c.uglySide
    _KEPT.append(tree)
    return tree, a, b, c

  def test_tree_iterator_goes_through_items(self) -> None:
    """'for item in QTreeWidgetItemIterator(tree)' gives every item, the
    tree's own cute objects, in Qt's order, as C++ reads '*it' and steps
    by '++it' until '*it' is no item."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    walked = [*QTreeWidgetItemIterator(tree)]
    self.assertEqual(len(walked), 3)
    for found, wanted in zip(walked, (a, b, c)):
      self.assertIs(found, wanted)
    self.assertEqual([one.text(0) for one in walked], ['a', 'b', 'c'])

  def test_tree_iterator_next_steps_and_stops(self) -> None:
    """'next(it)' gives the item it stands at and steps on; past the last
    it raises StopIteration, and keeps raising it, as Qt's operator does
    not step from there; 'iter(it)' is the iterator itself."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    it = QTreeWidgetItemIterator(tree)
    self.assertIs(iter(it), it)
    self.assertIs(next(it), a)
    self.assertIs(next(it), b)
    self.assertIs(next(it), c)
    with self.assertRaises(StopIteration):
      next(it)
    with self.assertRaises(StopIteration):
      next(it)

  def test_tree_iterator_takes_its_flags(self) -> None:
    """The flags of the iterator decide which items Qt's 'operator++()'
    stops at: HasChildren gives 'a' alone, NoChildren 'b' and 'c'."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    flag = QTreeWidgetItemIterator.IteratorFlag
    self.assertEqual(
        [one.text(0) for one in QTreeWidgetItemIterator(
            tree, flag.HasChildren)], ['a'])
    self.assertEqual(
        [one.text(0) for one in QTreeWidgetItemIterator(
            tree, flag.NoChildren)], ['b', 'c'])

  def test_tree_iterator_reversed(self) -> None:
    """'reversed(it)' goes back from the item it stands at to the first by
    Qt's 'operator--()' on a copy, and leaves 'it' where it stands; from
    past the last it gives nothing, as Qt's operator does not step back
    from there."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    it = QTreeWidgetItemIterator(c)
    back = [*reversed(it)]
    self.assertEqual(len(back), 3)
    for found, wanted in zip(back, (c, b, a)):
      self.assertIs(found, wanted)
    self.assertIs(next(it), c)
    self.assertEqual([*reversed(it)], [])
    it = QTreeWidgetItemIterator(tree)
    next(it)
    walk = reversed(it)
    #  The copy stands where 'it' stood at the call.
    next(it)
    self.assertEqual([one.text(0) for one in walk], ['b', 'a'])

  def test_tree_iterator_steps_by_count(self) -> None:
    """'it += n' and 'it -= n', Qt's 'operator+=' and 'operator-=', step
    as many times as 'next' and 'reversed' do once each."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    it = QTreeWidgetItemIterator(tree)
    it += 2
    self.assertIs(next(iter(QTreeWidgetItemIterator(it))), c)
    it -= 1
    self.assertIs(next(it), b)

  def test_tree_iterator_stands_on_its_tree(self) -> None:
    """Each form of 'QTreeWidgetItemIterator(...)' holds the tree it goes
    through, as Qt's iterator reads the model of the tree until it is
    removed: made of the tree, of an item of it (the tree of the item),
    and as a copy of another iterator; and the C++ iterator is made with
    it."""
    from cutienator.QtWidgets import QTreeWidgetItemIterator
    tree, a, b, c = self._tree()
    flag = QTreeWidgetItemIterator.IteratorFlag
    made = [QTreeWidgetItemIterator(tree),
            QTreeWidgetItemIterator(tree, flag.All),
            QTreeWidgetItemIterator(b),
            QTreeWidgetItemIterator(b, flag.NoChildren)]
    made.append(QTreeWidgetItemIterator(made[2]))
    made.append(copy.copy(made[0]))
    for it in made:
      held = it.__stands_on__
      self.assertEqual(len(held), 1)
      self.assertIs(held[0], tree)
      self.assertIsNotNone(it.uglySide.getAddress())
    self.assertIs(next(made[4]), b)

  def test_tree_iterator_refuses_no_tree(self) -> None:
    """None for the tree, and an item in no tree, are refused at once:
    Qt would read the model of no tree, and end the program."""
    from cutienator.QtWidgets import (QTreeWidgetItem,
                                      QTreeWidgetItemIterator)
    tree, a, b, c = self._tree()
    flag = QTreeWidgetItemIterator.IteratorFlag
    loose = QTreeWidgetItem(['loose'])
    for given in ((None,), (None, flag.All), (loose,), (loose, flag.All)):
      with self.assertRaises(ValueError):
        QTreeWidgetItemIterator(*given)
    tree.addTopLevelItem(loose)
    self.assertIs(next(QTreeWidgetItemIterator(loose)), loose)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QQmlSA.Binding.Bindings and QQmlSA.Method.Methods
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_sa_containers_empty(self) -> None:
    """An empty Bindings and an empty Methods give nothing by '__iter__',
    'begin', 'constBegin', 'end' and 'constEnd', each running Qt's
    function and the hand rituals of its iterator."""
    from cutienator.QtQmlCompiler import QQmlSA
    for container, tag in ((QQmlSA.Binding.Bindings(), 'bindings'),
                           (QQmlSA.Method.Methods(), 'methods')):
      rituals = ['ritual_cute_qml_sa_%s_iterator_%s' % (tag, one)
                 for one in ('equal', 'value', 'step')]
      self.assertEqual(self._orSkip(lambda: [*container], *rituals), [])
      for name in ('begin', 'constBegin', 'end', 'constEnd'):
        walk = self._orSkip(getattr(container, name), *rituals)
        self.assertEqual([*walk], [])

  def _checkWalk(self, outer: Any, module: Any, tag: str) -> None:
    """Checks '_walkFrom' of 'outer.Bindings' or 'outer.Methods' with a
    fake C++ side of two elements: each element read by the value ritual
    and made a cute object Python owns, the iterator stepped, both
    iterators removed, also when a read raises."""
    pre = 'ritual_cute_qml_sa_%s_iterator_' % tag
    inner = getattr(outer, outer.__name__ + 's')
    calls = []  # type: List[Any]
    state = {'at': 0}

    def callFrom(part: str, name: str, *args: Any) -> Any:
      """The rituals of the part, as C++ would answer for two elements:
      the iterator at 100 stands at element 0, 1, then at the end."""
      calls.append((part, name) + args)
      if name == pre + 'equal':
        return state['at'] == 2
      if name == pre + 'value':
        if state.get('raise', False):
          raise ValueError('read')
        return 5000 + state['at']
      if name == pre + 'step':
        state['at'] += 1
      return None

    fake = _FakeSide(_FakeUgly(calls, 100))
    ritual = 'ritual_of_the_start'
    rituals = SimpleNamespace(callFrom=callFrom)
    with mock.patch.object(module, 'Rituals', rituals):
      with mock.patch.object(
          outer, '_cuteOwning', staticmethod(lambda one: ('own', one))):
        walked = [*inner._walkFrom(fake, ritual)]
    self.assertEqual(walked, [('own', 5000), ('own', 5001)])
    names = [one[1] for one in calls]
    self.assertEqual(names[1], ritual)
    self.assertEqual(names.count(pre + 'value'), 2)
    self.assertEqual(names.count(pre + 'step'), 2)
    self.assertEqual(
        [one for one in names if one.startswith('ritual_drop_')],
        [names[-2], names[-1]])
    state['at'], state['raise'] = 0, True
    del calls[:]
    with mock.patch.object(module, 'Rituals', rituals):
      with self.assertRaises(ValueError):
        inner._walkFrom(fake, ritual)
    self.assertEqual(
        len([one for one in calls if one[1].startswith('ritual_drop_')]),
        2)

  def test_sa_bindings_walk(self) -> None:
    """The walk of QQmlSA.Binding.Bindings, on a fake C++ side."""
    from cutienator.QtQmlCompiler import QQmlSA
    import cutienator.QtQmlCompiler.QQmlSA._binding as module
    self._checkWalk(QQmlSA.Binding, module, 'bindings')

  def test_sa_methods_walk(self) -> None:
    """The walk of QQmlSA.Method.Methods, on a fake C++ side."""
    from cutienator.QtQmlCompiler import QQmlSA
    import cutienator.QtQmlCompiler.QQmlSA._method as module
    self._checkWalk(QQmlSA.Method, module, 'methods')

  def test_pass_manager_bindings_by_location_stays(self) -> None:
    """'bindingsByLocation' of QQmlSA.PassManager stays a stub raising
    NotImplementedError, as committed: he took it out on 2026-12-08 with
    what is out of Qt's public API, and it is taken out again on
    2026-12-12; no sigil file lists the two hand rituals that read its
    map."""
    from cutienator.occult import Rituals
    from cutienator.QtQmlCompiler import QQmlSA
    with self.assertRaises(NotImplementedError) as caught:
      QQmlSA.PassManager.bindingsByLocation()
    self.assertIn("'QQmlSA.PassManager.bindingsByLocation' has no cute "
                  "function yet", str(caught.exception))
    for name in ('ritual_cute_pass_manager_bindings_count',
                 'ritual_cute_pass_manager_bindings_take'):
      self.assertEqual(Rituals.getPartsOf(name), ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QWaylandOutput
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_wayland_output_subpixel_and_transform(self) -> None:
    """'setSubpixel' and 'setTransform' set what 'subpixel' and
    'transform' read back, and Qt tells of the change by its signals."""
    from cutienator.QtWaylandCompositor import QWaylandOutput
    output = self._orSkip(QWaylandOutput)
    _KEPT.append(output)
    self._orSkip(lambda: output.uglySide)
    seen = []  # type: List[str]
    output.subpixelChanged.connect(lambda: seen.append('subpixel'))
    output.transformChanged.connect(lambda: seen.append('transform'))
    for member in QWaylandOutput.Subpixel:
      output.setSubpixel(member)
      self.assertEqual(output.subpixel(), member)
    for member in QWaylandOutput.Transform:
      output.setTransform(member)
      self.assertEqual(output.transform(), member)
    self.assertIn('subpixel', seen)
    self.assertIn('transform', seen)
    with self.assertRaises(DispatchException):
      output.setSubpixel(QWaylandOutput.Transform.Transform90)
    with self.assertRaises(DispatchException):
      output.setTransform(99)
    #  worktoy's dispatch takes 3 as the member of that number, as every
    #  setter of an enum does.
    output.setTransform(3)
    self.assertEqual(output.transform(),
                     QWaylandOutput.Transform.Transform270)

  def test_wayland_output_setters_hand_the_number(self) -> None:
    """'setSubpixel' and 'setTransform' hand their ritual the address of
    an int holding the number of the member, read during the call by a
    fake Ugly, as Qt reads 'const Subpixel &' and 'const Transform &'; an
    int is taken as the member of that number, and a number no member has,
    None or a member of the other enum is refused before C++."""
    from cutienator.QtWaylandCompositor import QWaylandOutput
    read = []  # type: List[Any]

    class Reading:
      """Reads the int at the address each ritual is handed."""

      def call(self, ritualName: str, *args: Any) -> None:
        """Notes the ritual and the int it is handed the address of."""
        read.append((ritualName, ctypes.c_int.from_address(args[0]).value))

    output = QWaylandOutput.__new__(QWaylandOutput)
    output.__ugly_side__ = Reading()
    for member in QWaylandOutput.Subpixel:
      output.setSubpixel(member)
    for member in QWaylandOutput.Transform:
      output.setTransform(member)
    output.setTransform(3)
    sub = 'ritual_ZN14QWaylandOutput11setSubpixelERKNS_8SubpixelE'
    trans = 'ritual_ZN14QWaylandOutput12setTransformERKNS_9TransformE'
    self.assertEqual(read, [
        *((sub, member.value) for member in QWaylandOutput.Subpixel),
        *((trans, member.value) for member in QWaylandOutput.Transform),
        (trans, 3),
    ])
    self.assertEqual([one.value for one in QWaylandOutput.Subpixel],
                     [*range(6)])
    self.assertEqual([one.value for one in QWaylandOutput.Transform],
                     [*range(8)])
    del read[:]
    for wrong in (99, None, QWaylandOutput.Subpixel.SubpixelNone):
      with self.assertRaises(DispatchException):
        output.setTransform(wrong)
    with self.assertRaises(DispatchException):
      output.setSubpixel(QWaylandOutput.Transform.Transform90)
    self.assertEqual(read, [])

  def test_wayland_output_left_stubs(self) -> None:
    """'physicalSizeFollowsSize' and 'setPhysicalSizeFollowsSize' stay
    stubs, saying Qt defines them nowhere and what covers them."""
    from cutienator.QtWaylandCompositor import QWaylandOutput
    for name in ('physicalSizeFollowsSize', 'setPhysicalSizeFollowsSize'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(QWaylandOutput, name)()
      said = str(caught.exception)
      self.assertIn('defines it nowhere', said)
      self.assertIn('once a version of Qt defines it', said)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DCore
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_geometry_view_left_stubs(self) -> None:
    """'geometryFactory' and 'setGeometryFactory' of Qt3DCore's
    QGeometryView stay stubs, saying Qt defines them nowhere and what
    covers them."""
    from cutienator import Qt3DCore
    for name in ('geometryFactory', 'setGeometryFactory'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(Qt3DCore.QGeometryView, name)()
      said = str(caught.exception)
      self.assertIn('defined nowhere', said)
      self.assertIn('once a version of Qt defines it', said)

  def test_abstract_aspect_private_hooks_refused(self) -> None:
    """A Python aspect writing one of the hooks Qt declares private is
    refused, before C++, naming the hook: Qt would never call it."""
    from cutienator import Qt3DCore
    for name in ('executeCommand', 'jobsToExecute', 'onRegistered',
                 'onUnregistered', 'onEngineStartup', 'onEngineShutdown',
                 'jobsDone', 'frameDone'):
      aspect = type('Aspect', (Qt3DCore.QAbstractAspect,), {
          name: lambda self, *args: None})
      with self.assertRaises(NotImplementedError) as caught:
        aspect().uglySide
      self.assertIn("writes '%s' anew" % name, str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtGrpc
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_abstract_grpc_channel_left(self) -> None:
    """'QAbstractGrpcChannel()' stays refused, saying its abstract
    methods are private in Qt and given up on 2026-12-08."""
    from cutienator.QtGrpc import QAbstractGrpcChannel
    with self.assertRaises(NotImplementedError) as caught:
      QAbstractGrpcChannel()
    said = str(caught.exception)
    self.assertIn('Qt declares private', said)
    self.assertIn('2026-12-08', said)

  def _interceptorClasses(self) -> Any:
    """The two interceptor classes of metadata, and a class of a program
    built on both, which notes each call and adds to the metadata."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGrpc import QGrpcInitialMetadataInterceptor
    from cutienator.QtGrpc import QGrpcTrailingMetadataInterceptor
    seen = []  # type: List[Any]

    class Both(QGrpcInitialMetadataInterceptor,
               QGrpcTrailingMetadataInterceptor):
      """Adds a pair to the initial metadata, notes the trailing."""

      def onInitialMetadata(self, context: Any, metadata: Any) -> None:
        """Notes the call and adds to Qt's map."""
        seen.append(('initial', context, metadata, metadata.items()))
        metadata.insert(QByteArray(b'x-cute'), QByteArray(b'yes'))

      def onTrailingMetadata(self, context: Any, metadata: Any) -> None:
        """Notes the call."""
        seen.append(('trailing', context, metadata, metadata.items()))

    return (QGrpcInitialMetadataInterceptor,
            QGrpcTrailingMetadataInterceptor, Both, seen)

  def _metadata(self) -> Any:
    """A QMultiHash[QByteArray, QByteArray] of one pair, 'a' to '1'."""
    from cutienator.QtCore import QByteArray, QMultiHash
    return QMultiHash[QByteArray, QByteArray](
        [(QByteArray(b'a'), QByteArray(b'1'))])

  @staticmethod
  def _pairs(metadata: Any) -> list:
    """The pairs of a map of QByteArray, as bytes, sorted."""
    return sorted((bytes(key), bytes(value))
                  for key, value in metadata.items())

  def test_metadata_interceptors_hand_over(self) -> None:
    """Both interceptor classes of metadata hand their function to
    Python: '__virtual_left_out__' is gone, and an interceptor of a class
    of the program is taken by a QGrpcInterceptorChain, whose Qt calls
    the function written anew with the context and Qt's own map, changed
    in place."""
    from cutienator.QtGrpc import QGrpcInterceptionContext
    from cutienator.QtGrpc import QGrpcInterceptorChain
    initial, trailing, Both, seen = self._interceptorClasses()
    for cuteClass, name in ((initial, 'onInitialMetadata'),
                            (trailing, 'onTrailingMetadata')):
      self.assertNotIn('__virtual_left_out__', vars(cuteClass))
      self.assertIn(name, vars(cuteClass)['__virtual_functions__'])
    both = Both()
    self.assertEqual(
        QGrpcInterceptorChain._findInterceptorMask(both), 0x02 | 0x20)
    metadata = self._metadata()
    _KEPT.append(metadata)
    #  Memory standing in for Qt's QGrpcInterceptionContext, which
    #  Python cannot make: the function is handed its address alone.
    context = (ctypes.c_char * 64)()
    _KEPT.append(context)
    for place, kind in ((1, 'initial'), (5, 'trailing')):
      given = QGrpcInterceptorChain._callInterceptor(
          both, place, ctypes.addressof(context),
          metadata.uglySide.getAddress(), None)
      self.assertEqual(given, 0)
      self.assertEqual(seen[-1][0], kind)
      self.assertIsInstance(seen[-1][1], QGrpcInterceptionContext)
      self.assertIs(seen[-1][2], metadata)
    self.assertEqual(self._pairs(metadata),
                     [(b'a', b'1'), (b'x-cute', b'yes')])

  def test_metadata_interceptors_on_their_own(self) -> None:
    """An interceptor of a class built on one interceptor class of
    metadata is of its Cute++ class, which calls the function written
    anew when Qt calls Qt's; a class leaving it unwritten is refused."""
    from cutienator.occult import Rituals
    from worktoy.waitaminute.meta import MissingImplementation
    initial, trailing, Both, seen = self._interceptorClasses()
    for cuteClass, ritual, kind in (
        (initial,
         'ritual_ZN31QGrpcInitialMetadataInterceptor17onInitialMetadataER24'
         'QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E',
         'initial'),
        (trailing,
         'ritual_ZN32QGrpcTrailingMetadataInterceptor18onTrailingMetadataER'
         '24QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E',
         'trailing')):
      with self.assertRaises(MissingImplementation):
        type('Silent', (cuteClass,), {})()
      name = 'on%sMetadata' % kind.capitalize()
      one = type('One', (cuteClass,), {name: getattr(Both, name)})()
      _KEPT.append(one)
      address = self._orSkip(lambda: one.uglySide.getAddress())
      metadata = self._metadata()
      _KEPT.append(metadata)
      context = (ctypes.c_char * 64)()
      _KEPT.append(context)
      Rituals.callFrom(
          'QtGrpc', ritual, address, ctypes.addressof(context),
          metadata.uglySide.getAddress())
      self.assertFalse(Rituals.hasKeptException())
      self.assertEqual(seen[-1][0], kind)
      self.assertIs(seen[-1][2], metadata)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Left: functions Qt calls itself that Python cannot take over
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_rhi_widget_hooks_taken_over(self) -> None:
    """A QRhiWidget writing 'initialize' or 'render' anew is made since
    2026-12-14: both take a QRhiCommandBuffer, an eldritch class, written
    by hand that day on his order. Nothing of QRhiWidget is left to Qt
    alone."""
    from cutienator.QtWidgets import QApplication, QRhiWidget
    self.assertEqual(QRhiWidget.__virtual_left_out__, {})
    for name in ('initialize', 'render'):
      self.assertIn(name, QRhiWidget.__virtual_functions__)
    if not isinstance(self.app, QApplication):
      self.skipTest('a QRhiWidget needs a QApplication, and another '
                    'application was made before in this run')
    for name in ('initialize', 'render'):
      widget = type('Widget', (QRhiWidget,), {
          name: lambda self, cb: None})
      self.assertTrue(widget().uglySide.getAddress())

  def test_wayland_surfaces_initialize_refused(self) -> None:
    """A class built on QWaylandIviSurface, QWaylandWlShellSurface or
    QWaylandXdgSurface writing 'initialize' anew is refused, before C++:
    Qt declares the override private in each."""
    from cutienator.QtWaylandCompositor import QWaylandIviSurface
    from cutienator.QtWaylandCompositor import QWaylandWlShellSurface
    from cutienator.QtWaylandCompositor import QWaylandXdgSurface
    for base in (QWaylandIviSurface, QWaylandWlShellSurface,
                 QWaylandXdgSurface):
      surface = type('Surface', (base,), {
          'initialize': lambda self, *args: None})
      with self.assertRaises(NotImplementedError) as caught:
        surface().uglySide
      said = str(caught.exception)
      self.assertIn("writes 'initialize' anew", said)
      self.assertIn('%s::initialize()' % base.__name__, said)
