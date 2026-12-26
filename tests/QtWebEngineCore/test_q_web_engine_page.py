"""
TestQWebEnginePage asks each function of QWebEnginePage what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, QRect, QSizeF, QUrl
from cutienator.QtGui import QColor, QGuiApplication
from cutienator.QtWebChannel import QWebChannel
from cutienator.QtWebEngineCore import QWebEnginePage

from tests.charon_test import CharonTest


class TestQWebEnginePage(CharonTest):
  """The functions of QWebEnginePage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEnginePage()
    self.other = QWebEnginePage()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEnginePage::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_zoom_factor(self) -> None:
    """What 'zoomFactor' answers."""
    one, other = self.one, self.other
    #  qreal QWebEnginePage::zoomFactor() const
    self.assertAnswer(one.zoomFactor(), 1.0)
    self.assertAnswer(other.zoomFactor(), 1.0)

  def test_web_channel(self) -> None:
    """What 'webChannel' answers."""
    one, other = self.one, self.other
    #  QWebChannel *QWebEnginePage::webChannel() const
    self.assertIsNone(one.webChannel())
    self.assertIsNone(other.webChannel())

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QWebEnginePage::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.backgroundColor(), QColor(255, 255, 255, 255))

  def test_is_audio_muted(self) -> None:
    """What 'isAudioMuted' answers."""
    one, other = self.one, self.other
    #  bool QWebEnginePage::isAudioMuted() const
    self.assertAnswer(one.isAudioMuted(), False)
    self.assertAnswer(other.isAudioMuted(), False)

  def test_inspected_page(self) -> None:
    """What 'inspectedPage' answers."""
    one, other = self.one, self.other
    #  QWebEnginePage *QWebEnginePage::inspectedPage() const
    self.assertIsNone(one.inspectedPage())
    self.assertIsNone(other.inspectedPage())

  def test_dev_tools_page(self) -> None:
    """What 'devToolsPage' answers."""
    one, other = self.one, self.other
    #  QWebEnginePage *QWebEnginePage::devToolsPage() const
    self.assertIsNone(one.devToolsPage())
    self.assertIsNone(other.devToolsPage())

  def test_lifecycle_state(self) -> None:
    """What 'lifecycleState' answers."""
    one, other = self.one, self.other
    #  LifecycleState QWebEnginePage::lifecycleState() const
    self.assertAnswer(
        one.lifecycleState(), QWebEnginePage.LifecycleState.Active)
    self.assertAnswer(
        other.lifecycleState(), QWebEnginePage.LifecycleState.Active)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))

  def test_set_zoom_factor(self) -> None:
    """What 'setZoomFactor' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setZoomFactor(qreal factor)
    one.setZoomFactor(1.5)
    self.assertAnswer(one.zoomFactor(), 1.5)
    other.setZoomFactor(0.25)
    self.assertAnswer(other.zoomFactor(), 0.25)

  def test_set_web_channel(self) -> None:
    """What 'setWebChannel' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setWebChannel(QWebChannel *a0, quint32 worldId)
    a0 = QWebChannel()
    one.setWebChannel(a0, 2)
    a02 = QWebChannel()
    other.setWebChannel(a02, 3)
    a03 = QWebChannel()
    one.setWebChannel(a03)

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setBackgroundColor(const QColor &color)
    one.setBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.backgroundColor(), QColor(12, 34, 56, 255))
    other.setBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.backgroundColor(), QColor(200, 100, 50, 128))

  def test_set_audio_muted(self) -> None:
    """What 'setAudioMuted' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setAudioMuted(bool muted)
    one.setAudioMuted(True)
    self.assertAnswer(one.isAudioMuted(), True)
    other.setAudioMuted(False)

  def test_set_lifecycle_state(self) -> None:
    """What 'setLifecycleState' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::setLifecycleState(LifecycleState state)
    one.setLifecycleState(QWebEnginePage.LifecycleState.Frozen)
    other.setLifecycleState(QWebEnginePage.LifecycleState.Discarded)

  def test_made(self) -> None:
    """What a new QWebEnginePage answers."""
    #  QWebEnginePage::QWebEnginePage(QObject *parent)
    parent = QObject()
    made = QWebEnginePage(parent)
    parent2 = QObject()
    made = QWebEnginePage(parent2)
    made = QWebEnginePage()

  def test_load_started(self) -> None:
    """What 'loadStarted' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::loadStarted()
    self.assertEmits(one.loadStarted, (), ())
    self.assertEmits(other.loadStarted, (), ())

  def test_load_progress(self) -> None:
    """What 'loadProgress' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::loadProgress(int progress)
    self.assertEmits(one.loadProgress, (2,), (2,))
    self.assertEmits(other.loadProgress, (3,), (3,))

  def test_load_finished(self) -> None:
    """What 'loadFinished' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::loadFinished(bool ok)
    self.assertEmits(one.loadFinished, (True,), (True,))
    self.assertEmits(other.loadFinished, (False,), (False,))

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_geometry_change_requested(self) -> None:
    """What 'geometryChangeRequested' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::geometryChangeRequested(const QRect &geom)
    self.assertEmits(
        one.geometryChangeRequested,
        (QRect(2, 3, 40, 30),),
        (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.geometryChangeRequested,
        (QRect(-5, 10, 25, 15),),
        (QRect(-5, 10, 25, 15),))

  def test_window_close_requested(self) -> None:
    """What 'windowCloseRequested' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::windowCloseRequested()
    self.assertEmits(one.windowCloseRequested, (), ())
    self.assertEmits(other.windowCloseRequested, (), ())

  def test_feature_permission_requested(self) -> None:
    """What 'featurePermissionRequested' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::featurePermissionRequested(const QUrl
    #      &securityOrigin, QWebEnginePage::Feature feature)
    self.assertEmits(
        one.featurePermissionRequested,
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEnginePage.Feature.Geolocation),
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEnginePage.Feature.Geolocation))
    self.assertEmits(
        other.featurePermissionRequested,
        (
            QUrl('file:///home/me/notes.txt'),
            QWebEnginePage.Feature.LocalFontsAccess),
        (
            QUrl('file:///home/me/notes.txt'),
            QWebEnginePage.Feature.LocalFontsAccess))

  def test_feature_permission_request_canceled(self) -> None:
    """What 'featurePermissionRequestCanceled' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::featurePermissionRequestCanceled(const QUrl
    #      &securityOrigin, QWebEnginePage::Feature feature)
    self.assertEmits(
        one.featurePermissionRequestCanceled,
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEnginePage.Feature.Geolocation),
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEnginePage.Feature.Geolocation))
    self.assertEmits(
        other.featurePermissionRequestCanceled,
        (
            QUrl('file:///home/me/notes.txt'),
            QWebEnginePage.Feature.LocalFontsAccess),
        (
            QUrl('file:///home/me/notes.txt'),
            QWebEnginePage.Feature.LocalFontsAccess))

  def test_render_process_terminated(self) -> None:
    """What 'renderProcessTerminated' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::renderProcessTerminated(
    #      RenderProcessTerminationStatus terminationStatus, int exitCode)
    self.assertEmits(
        one.renderProcessTerminated,
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .AbnormalTerminationStatus,
            2),
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .AbnormalTerminationStatus,
            2))
    self.assertEmits(
        other.renderProcessTerminated,
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .KilledTerminationStatus,
            3),
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .KilledTerminationStatus,
            3))

  def test_title_changed(self) -> None:
    """What 'titleChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::titleChanged(const QString &title)
    self.assertEmits(one.titleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.titleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_url_changed(self) -> None:
    """What 'urlChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::urlChanged(const QUrl &url)
    self.assertEmits(
        one.urlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.urlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_icon_url_changed(self) -> None:
    """What 'iconUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::iconUrlChanged(const QUrl &url)
    self.assertEmits(
        one.iconUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.iconUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_zoom_factor_changed(self) -> None:
    """What 'zoomFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::zoomFactorChanged(qreal factor)
    self.assertEmits(one.zoomFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomFactorChanged, (0.25,), (0.25,))

  def test_scroll_position_changed(self) -> None:
    """What 'scrollPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::scrollPositionChanged(const QPointF &position)
    self.assertEmits(
        one.scrollPositionChanged,
        (QPointF(1.5, -2.0),),
        (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.scrollPositionChanged,
        (QPointF(-0.75, 3.25),),
        (QPointF(-0.75, 3.25),))

  def test_contents_size_changed(self) -> None:
    """What 'contentsSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::contentsSizeChanged(const QSizeF &size)
    self.assertEmits(
        one.contentsSizeChanged, (QSizeF(2.5, 4.0),), (QSizeF(2.5, 4.0),))
    self.assertEmits(
        other.contentsSizeChanged,
        (QSizeF(6.25, 1.5),),
        (QSizeF(6.25, 1.5),))

  def test_audio_muted_changed(self) -> None:
    """What 'audioMutedChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::audioMutedChanged(bool muted)
    self.assertEmits(one.audioMutedChanged, (True,), (True,))
    self.assertEmits(other.audioMutedChanged, (False,), (False,))

  def test_recently_audible_changed(self) -> None:
    """What 'recentlyAudibleChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::recentlyAudibleChanged(bool recentlyAudible)
    self.assertEmits(one.recentlyAudibleChanged, (True,), (True,))
    self.assertEmits(other.recentlyAudibleChanged, (False,), (False,))

  def test_render_process_pid_changed(self) -> None:
    """What 'renderProcessPidChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::renderProcessPidChanged(qint64 pid)
    self.assertEmits(one.renderProcessPidChanged, (2,), (2,))
    self.assertEmits(other.renderProcessPidChanged, (3,), (3,))

  def test_pdf_printing_finished(self) -> None:
    """What 'pdfPrintingFinished' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::pdfPrintingFinished(const QString &filePath, bool
    #      success)
    self.assertEmits(
        one.pdfPrintingFinished,
        ('Hello World', True),
        ('Hello World', True))
    self.assertEmits(
        other.pdfPrintingFinished, ('abcdefgh', False), ('abcdefgh', False))

  def test_print_requested(self) -> None:
    """What 'printRequested' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::printRequested()
    self.assertEmits(one.printRequested, (), ())
    self.assertEmits(other.printRequested, (), ())

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::visibleChanged(bool visible)
    self.assertEmits(one.visibleChanged, (True,), (True,))
    self.assertEmits(other.visibleChanged, (False,), (False,))

  def test_lifecycle_state_changed(self) -> None:
    """What 'lifecycleStateChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::lifecycleStateChanged(LifecycleState state)
    self.assertEmits(
        one.lifecycleStateChanged,
        (QWebEnginePage.LifecycleState.Frozen,),
        (QWebEnginePage.LifecycleState.Frozen,))
    self.assertEmits(
        other.lifecycleStateChanged,
        (QWebEnginePage.LifecycleState.Discarded,),
        (QWebEnginePage.LifecycleState.Discarded,))

  def test_recommended_state_changed(self) -> None:
    """What 'recommendedStateChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePage::recommendedStateChanged(LifecycleState state)
    self.assertEmits(
        one.recommendedStateChanged,
        (QWebEnginePage.LifecycleState.Frozen,),
        (QWebEnginePage.LifecycleState.Frozen,))
    self.assertEmits(
        other.recommendedStateChanged,
        (QWebEnginePage.LifecycleState.Discarded,),
        (QWebEnginePage.LifecycleState.Discarded,))

class TestQWebEnginePageOfQt(TestQWebEnginePage):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
