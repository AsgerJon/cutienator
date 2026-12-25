"""
TestQFutureInterfaceBase asks each function of QFutureInterfaceBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFutureInterfaceBase

from tests.charon_test import CharonTest


class TestQFutureInterfaceBase(CharonTest):
  """The functions of QFutureInterfaceBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFutureInterfaceBase()
    self.other = QFutureInterfaceBase()

  def test_progress_minimum(self) -> None:
    """What 'progressMinimum' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::progressMinimum() const
    self.assertAnswer(one.progressMinimum(), 0)
    self.assertAnswer(other.progressMinimum(), 0)

  def test_progress_maximum(self) -> None:
    """What 'progressMaximum' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::progressMaximum() const
    self.assertAnswer(one.progressMaximum(), 0)
    self.assertAnswer(other.progressMaximum(), 0)

  def test_is_progress_update_needed(self) -> None:
    """What 'isProgressUpdateNeeded' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isProgressUpdateNeeded() const
    self.assertAnswer(one.isProgressUpdateNeeded(), True)
    self.assertAnswer(other.isProgressUpdateNeeded(), True)

  def test_progress_value(self) -> None:
    """What 'progressValue' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::progressValue() const
    self.assertAnswer(one.progressValue(), 0)
    self.assertAnswer(other.progressValue(), 0)

  def test_progress_text(self) -> None:
    """What 'progressText' answers."""
    one, other = self.one, self.other
    #  QString QFutureInterfaceBase::progressText() const
    self.assertAnswer(one.progressText(), '')
    self.assertAnswer(other.progressText(), '')

  def test_result_count(self) -> None:
    """What 'resultCount' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::resultCount() const
    self.assertAnswer(one.resultCount(), 0)
    self.assertAnswer(other.resultCount(), 0)

  def test_query_state(self) -> None:
    """What 'queryState' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::queryState(State state) const
    self.assertAnswer(
        one.queryState(QFutureInterfaceBase.State.Running), False)
    self.assertAnswer(
        other.queryState(QFutureInterfaceBase.State.Pending), False)
    self.assertAnswer(
        one.queryState(QFutureInterfaceBase.State.Running), False)
    self.assertAnswer(
        other.queryState(QFutureInterfaceBase.State.Pending), False)

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_is_started(self) -> None:
    """What 'isStarted' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isStarted() const
    self.assertAnswer(one.isStarted(), False)
    self.assertAnswer(other.isStarted(), False)

  def test_is_canceled(self) -> None:
    """What 'isCanceled' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isCanceled() const
    self.assertAnswer(one.isCanceled(), False)
    self.assertAnswer(other.isCanceled(), False)

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_is_paused(self) -> None:
    """What 'isPaused' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isPaused() const
    self.assertAnswer(one.isPaused(), False)
    self.assertAnswer(other.isPaused(), False)

  def test_is_suspending(self) -> None:
    """What 'isSuspending' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isSuspending() const
    self.assertAnswer(one.isSuspending(), False)
    self.assertAnswer(other.isSuspending(), False)

  def test_is_suspended(self) -> None:
    """What 'isSuspended' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isSuspended() const
    self.assertAnswer(one.isSuspended(), False)
    self.assertAnswer(other.isSuspended(), False)

  def test_is_throttled(self) -> None:
    """What 'isThrottled' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isThrottled() const
    self.assertAnswer(one.isThrottled(), False)
    self.assertAnswer(other.isThrottled(), False)

  def test_is_result_ready_at(self) -> None:
    """What 'isResultReadyAt' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isResultReadyAt(int index) const
    self.assertAnswer(one.isResultReadyAt(2), False)
    self.assertAnswer(other.isResultReadyAt(3), False)
    self.assertAnswer(one.isResultReadyAt(5), False)
    self.assertAnswer(other.isResultReadyAt(7), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_load_state(self) -> None:
    """What 'loadState' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::loadState() const
    self.assertAnswer(one.loadState(), 0)
    self.assertAnswer(other.loadState(), 0)

  def test_is_add_results_if_canceled_enabled(self) -> None:
    """What 'isAddResultsIfCanceledEnabled' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isAddResultsIfCanceledEnabled() const
    self.assertAnswer(one.isAddResultsIfCanceledEnabled(), False)
    self.assertAnswer(other.isAddResultsIfCanceledEnabled(), False)

  def test_has_exception(self) -> None:
    """What 'hasException' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::hasException() const
    self.assertAnswer(one.hasException(), False)
    self.assertAnswer(other.hasException(), False)

  def test_is_chain_canceled(self) -> None:
    """What 'isChainCanceled' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isChainCanceled() const
    self.assertAnswer(one.isChainCanceled(), False)
    self.assertAnswer(other.isChainCanceled(), False)

  def test_set_filter_mode(self) -> None:
    """What 'setFilterMode' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setFilterMode(bool enable)
    one.setFilterMode(True)
    other.setFilterMode(False)

  def test_set_progress_range(self) -> None:
    """What 'setProgressRange' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setProgressRange(int minimum, int maximum)
    one.setProgressRange(2, 3)
    other.setProgressRange(3, 5)

  def test_set_progress_value(self) -> None:
    """What 'setProgressValue' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setProgressValue(int progressValue)
    one.setProgressValue(2)
    other.setProgressValue(3)

  def test_set_progress_value_and_text(self) -> None:
    """What 'setProgressValueAndText' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setProgressValueAndText(int progressValue,
    #      const QString &progressText)
    one.setProgressValueAndText(2, 'Hello World')
    other.setProgressValueAndText(3, 'abcdefgh')

  def test_set_expected_result_count(self) -> None:
    """What 'setExpectedResultCount' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setExpectedResultCount(int resultCount)
    one.setExpectedResultCount(2)
    other.setExpectedResultCount(3)

  def test_set_paused(self) -> None:
    """What 'setPaused' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setPaused(bool paused)
    one.setPaused(True)
    other.setPaused(False)

  def test_set_add_results_if_canceled_enabled(self) -> None:
    """What 'setAddResultsIfCanceledEnabled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setAddResultsIfCanceledEnabled(bool enable)
    one.setAddResultsIfCanceledEnabled(True)
    other.setAddResultsIfCanceledEnabled(False)

  def test_set_suspended(self) -> None:
    """What 'setSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setSuspended(bool suspend)
    one.setSuspended(True)
    other.setSuspended(False)

  def test_set_throttled(self) -> None:
    """What 'setThrottled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setThrottled(bool enable)
    one.setThrottled(True)
    other.setThrottled(False)

  def test_made(self) -> None:
    """What a new QFutureInterfaceBase answers."""
    one, other = self.one, self.other
    #  QFutureInterfaceBase::QFutureInterfaceBase(State initialState)
    made = QFutureInterfaceBase(QFutureInterfaceBase.State.Running)
    made = QFutureInterfaceBase(QFutureInterfaceBase.State.Pending)
    made = QFutureInterfaceBase()
    #  QFutureInterfaceBase::QFutureInterfaceBase(const QFutureInterfaceBase
    #      &other)
    made = QFutureInterfaceBase(other)
    made = QFutureInterfaceBase(one)

  def test_report_started(self) -> None:
    """What 'reportStarted' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportStarted()
    one.reportStarted()
    other.reportStarted()

  def test_report_finished(self) -> None:
    """What 'reportFinished' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportFinished()
    one.reportFinished()
    other.reportFinished()

  def test_report_canceled(self) -> None:
    """What 'reportCanceled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportCanceled()
    one.reportCanceled()
    other.reportCanceled()

  def test_report_results_ready(self) -> None:
    """What 'reportResultsReady' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportResultsReady(int beginIndex, int
    #      endIndex)
    one.reportResultsReady(2, 3)
    other.reportResultsReady(3, 5)

  def test_expected_result_count(self) -> None:
    """What 'expectedResultCount' answers."""
    one, other = self.one, self.other
    #  int QFutureInterfaceBase::expectedResultCount()
    self.assertAnswer(one.expectedResultCount(), 0)
    self.assertAnswer(other.expectedResultCount(), 0)

  def test_toggle_paused(self) -> None:
    """What 'togglePaused' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::togglePaused()
    one.togglePaused()
    other.togglePaused()

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancel()
    one.cancel()
    other.cancel()

  def test_cancel_and_finish(self) -> None:
    """What 'cancelAndFinish' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancelAndFinish()
    one.cancelAndFinish()
    other.cancelAndFinish()

  def test_cancel_chain(self) -> None:
    """What 'cancelChain' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancelChain()
    one.cancelChain()
    other.cancelChain()

  def test_toggle_suspended(self) -> None:
    """What 'toggleSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::toggleSuspended()
    one.toggleSuspended()
    other.toggleSuspended()

  def test_report_suspended(self) -> None:
    """What 'reportSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportSuspended() const
    one.reportSuspended()
    other.reportSuspended()

  def test_wait_for_next_result(self) -> None:
    """What 'waitForNextResult' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::waitForNextResult()
    self.assertAnswer(one.waitForNextResult(), False)
    self.assertAnswer(other.waitForNextResult(), False)

  def test_wait_for_result(self) -> None:
    """What 'waitForResult' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::waitForResult(int resultIndex)
    one.waitForResult(2)
    other.waitForResult(3)

  def test_wait_for_resume(self) -> None:
    """What 'waitForResume' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::waitForResume()
    one.waitForResume()
    other.waitForResume()

  def test_suspend_if_requested(self) -> None:
    """What 'suspendIfRequested' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::suspendIfRequested()
    one.suspendIfRequested()
    other.suspendIfRequested()
