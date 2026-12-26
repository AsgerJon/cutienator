"""
TestQFutureInterfaceBase asks each function of QFutureInterfaceBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QException, QFutureInterfaceBase

from tests.charon_test import CharonTest


class TestQFutureInterfaceBase(CharonTest):
  """The functions of QFutureInterfaceBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFutureInterfaceBase(QFutureInterfaceBase.State.Running)
    self.other = QFutureInterfaceBase()

  def test_thread_pool(self) -> None:
    """What 'threadPool' answers."""
    one, other = self.one, self.other
    #  QThreadPool *QFutureInterfaceBase::threadPool() const
    self.assertIsNone(one.threadPool())
    self.assertIsNone(other.threadPool())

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
        one.queryState(QFutureInterfaceBase.State.Running), True)
    self.assertAnswer(
        other.queryState(QFutureInterfaceBase.State.Pending), False)
    self.assertAnswer(
        one.queryState(QFutureInterfaceBase.State.Suspending), False)
    self.assertAnswer(
        other.queryState(QFutureInterfaceBase.State.Finished), False)

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isRunning() const
    self.assertAnswer(one.isRunning(), True)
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
    self.assertAnswer(one.loadState(), 1)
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

  def test_ref_t(self) -> None:
    """What 'refT' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::refT() const
    self.assertAnswer(one.refT(), True)
    self.assertAnswer(other.refT(), True)

  def test_deref_t(self) -> None:
    """What 'derefT' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::derefT() const
    self.assertAnswer(one.derefT(), True)
    self.assertAnswer(other.derefT(), True)

  def test_launch_async(self) -> None:
    """What 'launchAsync' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::launchAsync() const
    self.assertAnswer(one.launchAsync(), False)
    self.assertAnswer(other.launchAsync(), False)

  def test_is_running_or_pending(self) -> None:
    """What 'isRunningOrPending' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::isRunningOrPending() const
    self.assertAnswer(one.isRunningOrPending(), True)
    self.assertAnswer(other.isRunningOrPending(), False)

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
    self.assertAnswer(one.progressMinimum(), 2)
    self.assertAnswer(one.progressMaximum(), 3)
    self.assertAnswer(one.progressValue(), 2)
    other.setProgressRange(3, 5)
    self.assertAnswer(other.progressMinimum(), 3)
    self.assertAnswer(other.progressMaximum(), 5)
    self.assertAnswer(other.progressValue(), 3)

  def test_set_progress_value(self) -> None:
    """What 'setProgressValue' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setProgressValue(int progressValue)
    one.setProgressValue(2)
    self.assertAnswer(one.isProgressUpdateNeeded(), False)
    self.assertAnswer(one.progressValue(), 2)
    other.setProgressValue(3)
    self.assertAnswer(other.isProgressUpdateNeeded(), False)
    self.assertAnswer(other.progressValue(), 3)

  def test_set_progress_value_and_text(self) -> None:
    """What 'setProgressValueAndText' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setProgressValueAndText(int progressValue,
    #      const QString &progressText)
    one.setProgressValueAndText(2, 'Hello World')
    self.assertAnswer(one.isProgressUpdateNeeded(), False)
    self.assertAnswer(one.progressValue(), 2)
    self.assertAnswer(one.progressText(), 'Hello World')
    other.setProgressValueAndText(3, 'abcdefgh')
    self.assertAnswer(other.isProgressUpdateNeeded(), False)
    self.assertAnswer(other.progressValue(), 3)
    self.assertAnswer(other.progressText(), 'abcdefgh')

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
    self.assertAnswer(one.isPaused(), True)
    self.assertAnswer(one.isSuspending(), True)
    self.assertAnswer(one.loadState(), 17)
    other.setPaused(False)

  def test_set_add_results_if_canceled_enabled(self) -> None:
    """What 'setAddResultsIfCanceledEnabled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setAddResultsIfCanceledEnabled(bool enable)
    one.setAddResultsIfCanceledEnabled(True)
    self.assertAnswer(one.isAddResultsIfCanceledEnabled(), True)
    other.setAddResultsIfCanceledEnabled(False)

  def test_set_suspended(self) -> None:
    """What 'setSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setSuspended(bool suspend)
    one.setSuspended(True)
    self.assertAnswer(one.isPaused(), True)
    self.assertAnswer(one.isSuspending(), True)
    self.assertAnswer(one.loadState(), 17)
    other.setSuspended(False)

  def test_set_throttled(self) -> None:
    """What 'setThrottled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setThrottled(bool enable)
    one.setThrottled(True)
    self.assertAnswer(one.isThrottled(), True)
    self.assertAnswer(one.loadState(), 65)
    other.setThrottled(False)

  def test_set_launch_async(self) -> None:
    """What 'setLaunchAsync' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::setLaunchAsync(bool value)
    one.setLaunchAsync(True)
    self.assertAnswer(one.launchAsync(), True)
    other.setLaunchAsync(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::operator==(const QFutureInterfaceBase
    #      &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QFutureInterfaceBase(QFutureInterfaceBase.State.Running),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QFutureInterfaceBase::operator!=(const QFutureInterfaceBase
    #      &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QFutureInterfaceBase(QFutureInterfaceBase.State.Running),
        True)

  def test_made(self) -> None:
    """What a new QFutureInterfaceBase answers."""
    one, other = self.one, self.other
    #  QFutureInterfaceBase::QFutureInterfaceBase(State initialState)
    made = QFutureInterfaceBase(QFutureInterfaceBase.State.Running)
    made = QFutureInterfaceBase(QFutureInterfaceBase.State.Pending)
    self.assertAnswer(made.isRunning(), False)
    self.assertAnswer(made.loadState(), 128)
    made = QFutureInterfaceBase()
    self.assertAnswer(made.isRunning(), False)
    self.assertAnswer(made.loadState(), 0)
    self.assertAnswer(made.isRunningOrPending(), False)
    #  QFutureInterfaceBase::QFutureInterfaceBase(const QFutureInterfaceBase
    #      &other)
    made = QFutureInterfaceBase(other)
    self.assertAnswer(made.isRunning(), False)
    self.assertAnswer(made.loadState(), 0)
    self.assertAnswer(made.isRunningOrPending(), False)
    made = QFutureInterfaceBase(one)

  def test_report_started(self) -> None:
    """What 'reportStarted' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportStarted()
    one.reportStarted()
    self.assertAnswer(one.isStarted(), True)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.loadState(), 3)
    other.reportStarted()
    self.assertAnswer(other.isRunning(), True)
    self.assertAnswer(other.isStarted(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.loadState(), 3)
    self.assertAnswer(other.isRunningOrPending(), True)

  def test_report_finished(self) -> None:
    """What 'reportFinished' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportFinished()
    one.reportFinished()
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.loadState(), 4)
    self.assertAnswer(one.isRunningOrPending(), False)
    other.reportFinished()
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.loadState(), 4)

  def test_report_canceled(self) -> None:
    """What 'reportCanceled' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportCanceled()
    one.reportCanceled()
    self.assertAnswer(one.isCanceled(), True)
    self.assertAnswer(one.loadState(), 9)
    self.assertAnswer(one.isChainCanceled(), True)
    other.reportCanceled()
    self.assertAnswer(other.isCanceled(), True)
    self.assertAnswer(other.loadState(), 8)
    self.assertAnswer(other.isChainCanceled(), True)

  def test_report_exception(self) -> None:
    """What 'reportException' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportException(const QException &e)
    one.reportException(QException())
    self.assertAnswer(one.isCanceled(), True)
    self.assertAnswer(one.loadState(), 9)
    self.assertAnswer(one.hasException(), True)
    self.assertAnswer(one.isChainCanceled(), True)
    other.reportException(QException())
    self.assertAnswer(other.isCanceled(), True)
    self.assertAnswer(other.loadState(), 8)
    self.assertAnswer(other.hasException(), True)
    self.assertAnswer(other.isChainCanceled(), True)

  def test_report_results_ready(self) -> None:
    """What 'reportResultsReady' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportResultsReady(int beginIndex, int
    #      endIndex)
    one.reportResultsReady(2, 3)
    self.assertAnswer(one.isProgressUpdateNeeded(), False)
    self.assertAnswer(one.progressValue(), 1)
    other.reportResultsReady(3, 5)
    self.assertAnswer(other.isProgressUpdateNeeded(), False)
    self.assertAnswer(other.progressValue(), 2)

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
    self.assertAnswer(one.isPaused(), True)
    self.assertAnswer(one.isSuspending(), True)
    self.assertAnswer(one.loadState(), 17)
    other.togglePaused()
    self.assertAnswer(other.isPaused(), True)
    self.assertAnswer(other.isSuspending(), True)
    self.assertAnswer(other.loadState(), 16)

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancel()
    one.cancel()
    self.assertAnswer(one.isCanceled(), True)
    self.assertAnswer(one.loadState(), 9)
    self.assertAnswer(one.isChainCanceled(), True)
    other.cancel()
    self.assertAnswer(other.isCanceled(), True)
    self.assertAnswer(other.loadState(), 8)
    self.assertAnswer(other.isChainCanceled(), True)
    #  void QFutureInterfaceBase::cancel(CancelMode mode)
    one.cancel(QFutureInterfaceBase.CancelMode.CancelAndFinish)
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.loadState(), 12)
    self.assertAnswer(one.isRunningOrPending(), False)
    other.cancel(QFutureInterfaceBase.CancelMode.CancelAndFinish)
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.loadState(), 12)

  def test_cancel_and_finish(self) -> None:
    """What 'cancelAndFinish' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancelAndFinish()
    one.cancelAndFinish()
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(one.isCanceled(), True)
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.loadState(), 12)
    self.assertAnswer(one.isChainCanceled(), True)
    self.assertAnswer(one.isRunningOrPending(), False)
    other.cancelAndFinish()
    self.assertAnswer(other.isCanceled(), True)
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.loadState(), 12)
    self.assertAnswer(other.isChainCanceled(), True)

  def test_cancel_chain(self) -> None:
    """What 'cancelChain' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cancelChain()
    one.cancelChain()
    self.assertAnswer(one.isCanceled(), True)
    self.assertAnswer(one.loadState(), 9)
    self.assertAnswer(one.isChainCanceled(), True)
    other.cancelChain()
    self.assertAnswer(other.isCanceled(), True)
    self.assertAnswer(other.loadState(), 8)
    self.assertAnswer(other.isChainCanceled(), True)
    #  void QFutureInterfaceBase::cancelChain(CancelMode mode)
    one.cancelChain(QFutureInterfaceBase.CancelMode.CancelAndFinish)
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.loadState(), 12)
    self.assertAnswer(one.isRunningOrPending(), False)
    other.cancelChain(QFutureInterfaceBase.CancelMode.CancelAndFinish)
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.loadState(), 12)

  def test_toggle_suspended(self) -> None:
    """What 'toggleSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::toggleSuspended()
    one.toggleSuspended()
    self.assertAnswer(one.isPaused(), True)
    self.assertAnswer(one.isSuspending(), True)
    self.assertAnswer(one.loadState(), 17)
    other.toggleSuspended()
    self.assertAnswer(other.isPaused(), True)
    self.assertAnswer(other.isSuspending(), True)
    self.assertAnswer(other.loadState(), 16)

  def test_report_suspended(self) -> None:
    """What 'reportSuspended' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reportSuspended() const
    one.reportSuspended()
    other.reportSuspended()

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

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::swap(QFutureInterfaceBase &other)
    one.swap(other)
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(one.loadState(), 0)
    self.assertAnswer(one.isRunningOrPending(), False)
    other.swap(one)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::reset()
    one.reset()
    other.reset()

  def test_rethrow_possible_exception(self) -> None:
    """What 'rethrowPossibleException' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::rethrowPossibleException()
    one.rethrowPossibleException()
    other.rethrowPossibleException()

  def test_clean_continuation(self) -> None:
    """What 'cleanContinuation' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::cleanContinuation()
    one.cleanContinuation()
    other.cleanContinuation()

  def test_run_continuation(self) -> None:
    """What 'runContinuation' answers."""
    one, other = self.one, self.other
    #  void QFutureInterfaceBase::runContinuation() const
    one.runContinuation()
    other.runContinuation()
