"""
TestStubsByHandG20QtNetworkAuthMore tests the stubs of QAbstractOAuth,
QOAuth1 and QOpcUaX509ExtensionSubjectAlternativeName written by hand on
2026-12-06: the ModifyParametersFunction of QAbstractOAuth, a function of
Python Qt keeps and calls; the credentials of QOAuth1, Qt's std::pair of
two texts, a tuple of two str; and the entries of the subject alternative
name, a list of std::pair, a list of tuples. They run against the real
target files. Where a check stands on a ritual the target files here do
not have yet (one written by hand on 2026-12-06), it is skipped, saying
so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestStubsByHandG20QtNetworkAuthMore(BaseTest):
  """The stubs of group g20 written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _createOAuth(self) -> Any:
    """Gives a new QOAuth1 with a QNetworkAccessManager of its own, its
    child, so that the manager lives as long as the QOAuth1."""
    from cutienator.QtNetwork import QNetworkAccessManager
    from cutienator.QtNetworkAuth import QOAuth1
    oauth = QOAuth1()
    manager = QNetworkAccessManager(oauth)
    oauth.setNetworkAccessManager(manager)
    return oauth

  def _requestToken(self, oauth: Any, token: Any) -> Any:
    """Asks for the token credentials at a port nothing listens on: Qt
    prepares and signs the request at once, and sends it later."""
    from cutienator.QtCore import QUrl
    from cutienator.QtNetwork import QNetworkAccessManager
    return oauth.requestTokenCredentials(
        QNetworkAccessManager.Operation.PostOperation,
        QUrl('http://127.0.0.1:9/token'), token)

  #  QOAuth1: clientCredentials, tokenCredentials

  def test_client_credentials(self) -> None:
    """The pair set by the two texts comes back as a tuple of two str."""
    oauth = self._createOAuth()
    self.assertEqual(self._orSkip(oauth.clientCredentials), ('', ''))
    oauth.setClientCredentials('id', 'shh')
    found = oauth.clientCredentials()
    self.assertIs(type(found), tuple)
    self.assertEqual(found, ('id', 'shh'))
    oauth.setClientSharedSecret('æøå ✓')
    self.assertEqual(oauth.clientCredentials(), ('id', 'æøå ✓'))
    self.assertEqual(oauth.clientSharedSecret(), 'æøå ✓')

  def test_token_credentials(self) -> None:
    """The token and its secret, as a tuple of two str."""
    oauth = self._createOAuth()
    self.assertEqual(self._orSkip(oauth.tokenCredentials), ('', ''))
    oauth.setTokenCredentials('tok', 'sec')
    self.assertEqual(oauth.tokenCredentials(), ('tok', 'sec'))
    oauth.setTokenSecret('')
    self.assertEqual(oauth.tokenCredentials(), ('tok', ''))

  #  QOAuth1: requestTokenCredentials

  def test_request_token_refused(self) -> None:
    """What C++ takes for no pair of texts is refused before Qt."""
    oauth = self._createOAuth()
    for token in ('ab', b'ab', ('a',), ('a', 'b', 'c'), ('a', 1),
                  (None, 'b'), 5, {'a': 'b'}):
      with self.assertRaises((TypeError, TypeException), msg=repr(token)):
        self._requestToken(oauth, token)

  def test_request_token_parameters_refused(self) -> None:
    """Parameters no QMap[str, QVariant] is made of are refused before
    Qt, None among them, as the generated overloads refuse them."""
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtNetwork import QNetworkAccessManager
    oauth = self._createOAuth()
    #  '{'x': 1}' is taken since 2026-12-20 (the ledger's P173): a plain
    #  value is a QVariant there. What no QVariant is made of is refused.
    for parameters in (None, {'x': object()}, {1: QVariant('y')}, 5, 'ab'):
      with self.assertRaises(TypeException, msg=repr(parameters)):
        oauth.requestTokenCredentials(
            QNetworkAccessManager.Operation.PostOperation,
            QUrl('http://127.0.0.1:9/token'), ('tok', 'sec'), parameters)

  def test_request_token_parameters_dict(self) -> None:
    """A dict of QVariant is made into the map Qt signs."""
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtNetwork import QNetworkAccessManager
    oauth = self._createOAuth()
    seen = []
    self._orSkip(lambda: oauth.setModifyParametersFunction(
        lambda stage, parameters: seen.append(
            parameters.value('scope').toString())))
    oauth.requestTokenCredentials(
        QNetworkAccessManager.Operation.GetOperation,
        QUrl('http://127.0.0.1:9/token'), ('tok', 'sec'),
        {'scope': QVariant('read')})
    self.assertEqual(seen, ['read'])

  def test_request_token(self) -> None:
    """The pair reaches Qt: the request Qt signs carries the token, and
    a list of two str does as a tuple."""
    oauth = self._createOAuth()
    oauth.setClientCredentials('id', 'shh')
    reply = self._orSkip(lambda: self._requestToken(oauth, ('tok', 'sec')))
    self.assertIsNotNone(reply)
    header = bytes(reply.request().rawHeader('Authorization'))
    self.assertIn(b'oauth_token="tok"', header)
    self.assertIn(b'oauth_consumer_key="id"', header)
    reply = self._requestToken(oauth, ['other', 'sec'])
    header = bytes(reply.request().rawHeader('Authorization'))
    self.assertIn(b'oauth_token="other"', header)

  def test_request_token_parameters(self) -> None:
    """The parameters given are signed with the pair."""
    from cutienator.QtCore import QMap, QUrl, QVariant
    from cutienator.QtNetwork import QNetworkAccessManager
    oauth = self._createOAuth()
    seen = []
    self._orSkip(lambda: oauth.setModifyParametersFunction(
        lambda stage, parameters: seen.append(dict(
            (key, parameters.value(key).toString())
            for key in parameters.keys()))))
    parameters = QMap[str, QVariant]()
    parameters.insert('scope', QVariant('read'))
    oauth.requestTokenCredentials(
        QNetworkAccessManager.Operation.GetOperation,
        QUrl('http://127.0.0.1:9/token'), ('tok', 'sec'), parameters)
    self.assertEqual(seen[-1]['scope'], 'read')
    self.assertEqual(seen[-1]['oauth_token'], 'tok')

  #  QAbstractOAuth: modifyParametersFunction, setModifyParametersFunction

  def test_modify_parameters_function(self) -> None:
    """None at first; the function set is given back itself; None sets
    none."""
    oauth = self._createOAuth()
    self.assertIsNone(self._orSkip(oauth.modifyParametersFunction))

    def modify(stage: Any, parameters: Any) -> None:
      """Changes nothing."""

    self._orSkip(lambda: oauth.setModifyParametersFunction(modify))
    self.assertIs(oauth.modifyParametersFunction(), modify)
    oauth.setModifyParametersFunction(None)
    self.assertIsNone(oauth.modifyParametersFunction())

  def test_modify_parameters_refused(self) -> None:
    """What cannot be called, or not with the stage and the map, is
    refused before Qt."""
    oauth = self._createOAuth()
    with self.assertRaises(TypeException):
      oauth.setModifyParametersFunction(5)
    with self.assertRaises(TypeError):
      oauth.setModifyParametersFunction(lambda stage: None)
    with self.assertRaises(TypeError):
      oauth.setModifyParametersFunction(lambda a, b, c: None)
    #  Neither reached Qt.
    self.assertIsNone(self._orSkip(oauth.modifyParametersFunction))

  def test_modify_parameters_called(self) -> None:
    """Qt calls the function with the stage and its own map, which holds
    the token of the pair given."""
    from cutienator.QtCore import QMultiMap, QVariant
    from cutienator.QtNetworkAuth import QAbstractOAuth
    oauth = self._createOAuth()
    seen = []

    def modify(stage: Any, parameters: Any) -> None:
      """Notes what Qt hands over, and adds a parameter."""
      seen.append((stage, type(parameters), parameters.value(
          'oauth_token').toString()))
      parameters.insert('extra', QVariant('1'))

    self._orSkip(lambda: oauth.setModifyParametersFunction(modify))
    self._requestToken(oauth, ('tok', 'sec'))
    self.assertEqual(len(seen), 1)
    stage, kind, token = seen[0]
    self.assertIs(stage, QAbstractOAuth.Stage.RequestingAccessToken)
    self.assertTrue(issubclass(kind, QMultiMap[str, QVariant]))
    self.assertEqual(token, 'tok')

  def test_modify_parameters_raises(self) -> None:
    """What the function raises is raised where Python was."""
    oauth = self._createOAuth()

    def modify(stage: Any, parameters: Any) -> None:
      """Raises."""
      raise ValueError('from modify')

    self._orSkip(lambda: oauth.setModifyParametersFunction(modify))
    with self.assertRaises(ValueError):
      self._requestToken(oauth, ('tok', 'sec'))

  def test_modify_parameters_let_go(self) -> None:
    """Python lets go of a function when Qt does: another set in its
    place, or None."""
    oauth = self._createOAuth()

    class Modify:
      """A callable object, which a weak reference can follow."""

      def __call__(self, stage: Any, parameters: Any) -> None:
        """Changes nothing."""

    first, second = Modify(), Modify()
    firstRef, secondRef = weakref.ref(first), weakref.ref(second)
    self._orSkip(lambda: oauth.setModifyParametersFunction(first))
    del first
    gc.collect()
    self.assertIsNotNone(firstRef())
    self.assertIs(oauth.modifyParametersFunction(), firstRef())
    oauth.setModifyParametersFunction(second)
    del second
    gc.collect()
    self.assertIsNone(firstRef())
    self.assertIs(oauth.modifyParametersFunction(), secondRef())
    oauth.setModifyParametersFunction(None)
    gc.collect()
    self.assertIsNone(secondRef())

  def test_modify_parameters_removed(self) -> None:
    """Python lets go of a function when Qt removes the QAbstractOAuth
    holding it."""
    from cutienator.QtCore import QCoreApplication, QEvent
    oauth = self._createOAuth()

    class Modify:
      """A callable object, which a weak reference can follow."""

      def __call__(self, stage: Any, parameters: Any) -> None:
        """Changes nothing."""

    modify = Modify()
    alive = weakref.ref(modify)
    self._orSkip(lambda: oauth.setModifyParametersFunction(modify))
    del modify
    oauth.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    gc.collect()
    self.assertIsNone(alive())
    with self.assertRaises(RuntimeError):
      oauth.modifyParametersFunction()

  def test_modify_parameters_shared(self) -> None:
    """Two objects may hold one function; each keeps it while it holds
    it."""
    left, right = self._createOAuth(), self._createOAuth()

    def modify(stage: Any, parameters: Any) -> None:
      """Changes nothing."""

    self._orSkip(lambda: left.setModifyParametersFunction(modify))
    right.setModifyParametersFunction(modify)
    left.setModifyParametersFunction(None)
    self.assertIs(right.modifyParametersFunction(), modify)
    self.assertIsNone(left.modifyParametersFunction())

  def test_modify_parameters_call_of_cpp(self) -> None:
    """A ModifyParametersFunction of C++ is called through the function
    of Python '_createModifyParametersCall' gives: here a copy of one
    Python set, so the call reaches the function of Python again."""
    from cutienator.QtCore import QMultiMap, QVariant
    from cutienator.QtNetworkAuth import QAbstractOAuth
    oauth = self._createOAuth()
    seen = []

    def modify(stage: Any, parameters: Any) -> None:
      """Notes the stage and changes the map."""
      seen.append(stage)
      parameters.insert('added', QVariant('yes'))

    self._orSkip(lambda: oauth.setModifyParametersFunction(modify))
    copy = oauth.uglySide.call(
        'ritual_ZNK14QAbstractOAuth24modifyParametersFunctionEv')
    call = QAbstractOAuth._createModifyParametersCall(copy)
    parameters = QMultiMap[str, QVariant]()
    call(QAbstractOAuth.Stage.RefreshingAccessToken, parameters)
    self.assertEqual(seen, [QAbstractOAuth.Stage.RefreshingAccessToken])
    self.assertEqual(parameters.value('added').toString(), 'yes')
    with self.assertRaises(TypeException):
      call(2, parameters)
    with self.assertRaises(TypeException):
      call(QAbstractOAuth.Stage.RefreshingAccessToken, {'a': 1})
    #  The copy holds the function too, until the function calling it
    #  goes.
    oauth.setModifyParametersFunction(None)
    alive = weakref.ref(modify)
    del modify
    gc.collect()
    self.assertIsNotNone(alive())
    del call
    gc.collect()
    self.assertIsNone(alive())

  #  QOpcUaX509ExtensionSubjectAlternativeName: entries

  def test_subject_alternative_name_entries(self) -> None:
    """The entries added come back as a list of tuples, in order."""
    from cutienator.QtOpcUa import QOpcUaX509ExtensionSubjectAlternativeName
    name = QOpcUaX509ExtensionSubjectAlternativeName()
    Type = QOpcUaX509ExtensionSubjectAlternativeName.Type
    try:
      self.assertEqual(self._orSkip(name.entries), [])
    except FileNotFoundError as missing:
      self.skipTest('no target file of QtOpcUa on this machine: %s'
                    % str(missing)[:120])
    name.addEntry(Type.DNS, 'example.com')
    name.addEntry(Type.URI, 'urn:cute:app')
    name.addEntry(Type.Email, 'æ@example.com')
    found = name.entries()
    self.assertIs(type(found), list)
    self.assertEqual(found, [
        (Type.DNS, 'example.com'),
        (Type.URI, 'urn:cute:app'),
        (Type.Email, 'æ@example.com'),
    ])
    self.assertIs(found[0][0], Type.DNS)
    name.addEntry(Type.IP, '127.0.0.1')
    self.assertEqual(len(found), 3)
    self.assertEqual(name.entries()[-1], (Type.IP, '127.0.0.1'))
