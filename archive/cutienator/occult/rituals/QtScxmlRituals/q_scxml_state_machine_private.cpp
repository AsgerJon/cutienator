//  Written by hand on 2026-11-25 from
//  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's StateTable is a typedef of the class, so its Array is written
//  QScxmlStateMachinePrivate::StateTable::Array. Not written: the
//  functions taking or giving a std::vector ('stateNames',
//  'historyStates', 'selectTransitions', 'getProperAncestors',
//  'getChildStates', 'allInFinalStates', 'someInFinalStates').
//  'invokedServicesActualCalculation' gives a QList, written as a new
//  list given as an address.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#include <QtScxml/qscxmlinvokableservice.h>
#include <QtCore/qstring.h>
#include <utility>

//  QScxmlStateMachine *QScxmlStateMachinePrivate::q_func()
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZN25QScxmlStateMachinePrivate6q_funcEv(
    QScxmlStateMachinePrivate *self) {
  return self->q_func();
}

//  const QScxmlStateMachine *QScxmlStateMachinePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QScxmlStateMachine *ritual_ZNK25QScxmlStateMachinePrivate6q_funcEv(
    const QScxmlStateMachinePrivate *self) {
  return self->q_func();
}

//  QScxmlStateMachinePrivate::QScxmlStateMachinePrivate(const QMetaObject
//      *qMetaObject)
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate *ritual_ZN25QScxmlStateMachinePrivateC1EPK11QMetaObject(
    const QMetaObject *qMetaObject) {
  return new QScxmlStateMachinePrivate(qMetaObject);
}

//  QScxmlStateMachinePrivate::~QScxmlStateMachinePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivateD1Ev(
    QScxmlStateMachinePrivate *self) {
  delete self;
}

//  QScxmlStateMachinePrivate
//      *QScxmlStateMachinePrivate::get(QScxmlStateMachine *t)
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate *ritual_ZN25QScxmlStateMachinePrivate3getEP18QScxmlStateMachine(
    QScxmlStateMachine *t) {
  return QScxmlStateMachinePrivate::get(t);
}

//  QString QScxmlStateMachinePrivate::generateSessionId(const QString
//      &prefix)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QScxmlStateMachinePrivate17generateSessionIdERK7QString(
    const QString *prefix) {
  return new QString(QScxmlStateMachinePrivate::generateSessionId(*prefix));
}

//  ParserData *QScxmlStateMachinePrivate::parserData()
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::ParserData *ritual_ZN25QScxmlStateMachinePrivate10parserDataEv(
    QScxmlStateMachinePrivate *self) {
  return self->parserData();
}

//  void QScxmlStateMachinePrivate::setIsInvoked(bool invoked)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate12setIsInvokedEb(
    QScxmlStateMachinePrivate *self,
    bool invoked) {
  self->setIsInvoked(invoked);
}

//  void QScxmlStateMachinePrivate::addService(int invokingState)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate10addServiceEi(
    QScxmlStateMachinePrivate *self,
    int invokingState) {
  self->addService(invokingState);
}

//  void QScxmlStateMachinePrivate::removeService(int invokingState)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate13removeServiceEi(
    QScxmlStateMachinePrivate *self,
    int invokingState) {
  self->removeService(invokingState);
}

//  QScxmlInvokableServiceFactory
//      *QScxmlStateMachinePrivate::serviceFactory(int id)
extern "C" Q_DECL_EXPORT
QScxmlInvokableServiceFactory *ritual_ZN25QScxmlStateMachinePrivate14serviceFactoryEi(
    QScxmlStateMachinePrivate *self,
    int id) {
  return self->serviceFactory(id);
}

//  bool QScxmlStateMachinePrivate::executeInitialSetup()
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QScxmlStateMachinePrivate19executeInitialSetupEv(
    QScxmlStateMachinePrivate *self) {
  return self->executeInitialSetup();
}

//  void QScxmlStateMachinePrivate::routeEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate10routeEventEP11QScxmlEvent(
    QScxmlStateMachinePrivate *self,
    QScxmlEvent *event) {
  self->routeEvent(event);
}

//  void QScxmlStateMachinePrivate::postEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate9postEventEP11QScxmlEvent(
    QScxmlStateMachinePrivate *self,
    QScxmlEvent *event) {
  self->postEvent(event);
}

//  void QScxmlStateMachinePrivate::submitDelayedEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate18submitDelayedEventEP11QScxmlEvent(
    QScxmlStateMachinePrivate *self,
    QScxmlEvent *event) {
  self->submitDelayedEvent(event);
}

//  void QScxmlStateMachinePrivate::submitError(const QString &type, const
//      QString &msg, const QString &sendid)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate11submitErrorERK7QStringS2_S2_(
    QScxmlStateMachinePrivate *self,
    const QString *type,
    const QString *msg,
    const QString *sendid) {
  self->submitError(*type, *msg, *sendid);
}

//  void QScxmlStateMachinePrivate::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate5startEv(
    QScxmlStateMachinePrivate *self) {
  self->start();
}

//  void QScxmlStateMachinePrivate::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate5pauseEv(
    QScxmlStateMachinePrivate *self) {
  self->pause();
}

//  void QScxmlStateMachinePrivate::processEvents()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate13processEventsEv(
    QScxmlStateMachinePrivate *self) {
  self->processEvents();
}

//  void QScxmlStateMachinePrivate::setEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate8setEventEP11QScxmlEvent(
    QScxmlStateMachinePrivate *self,
    QScxmlEvent *event) {
  self->setEvent(event);
}

//  void QScxmlStateMachinePrivate::resetEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate10resetEventEv(
    QScxmlStateMachinePrivate *self) {
  self->resetEvent();
}

//  void QScxmlStateMachinePrivate::emitStateActive(int stateIndex, bool
//      active)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate15emitStateActiveEib(
    QScxmlStateMachinePrivate *self,
    int stateIndex,
    bool active) {
  self->emitStateActive(stateIndex, active);
}

//  void QScxmlStateMachinePrivate::emitInvokedServicesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate26emitInvokedServicesChangedEv(
    QScxmlStateMachinePrivate *self) {
  self->emitInvokedServicesChanged();
}

//  void QScxmlStateMachinePrivate::attach(QScxmlStateMachineInfo *info)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate6attachEP22QScxmlStateMachineInfo(
    QScxmlStateMachinePrivate *self,
    QScxmlStateMachineInfo *info) {
  self->attach(info);
}

//  const OrderedSet &QScxmlStateMachinePrivate::configuration() const
extern "C" Q_DECL_EXPORT
const QScxmlStateMachinePrivate::OrderedSet *ritual_ZNK25QScxmlStateMachinePrivate13configurationEv(
    const QScxmlStateMachinePrivate *self) {
  return &(self->configuration());
}

//  void QScxmlStateMachinePrivate::updateMetaCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate15updateMetaCacheEv(
    QScxmlStateMachinePrivate *self) {
  self->updateMetaCache();
}

//  void QScxmlStateMachinePrivate::exitInterpreter()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate15exitInterpreterEv(
    QScxmlStateMachinePrivate *self) {
  self->exitInterpreter();
}

//  void QScxmlStateMachinePrivate::returnDoneEvent(QScxmlExecutableContent::
//      ContainerId doneData)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate15returnDoneEventEi(
    QScxmlStateMachinePrivate *self,
    QScxmlExecutableContent::ContainerId doneData) {
  self->returnDoneEvent(doneData);
}

//  bool QScxmlStateMachinePrivate::nameMatch(const StateTable::Array
//      &patterns, QScxmlEvent *event) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate9nameMatchERKN23QScxmlExecutableContent10StateTable5ArrayEP11QScxmlEvent(
    const QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::StateTable::Array *patterns,
    QScxmlEvent *event) {
  return self->nameMatch(*patterns, event);
}

//  void QScxmlStateMachinePrivate::removeConflictingTransitions(OrderedSet
//      *enabledTransitions) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate28removeConflictingTransitionsEPNS_10OrderedSetE(
    const QScxmlStateMachinePrivate *self,
    QScxmlStateMachinePrivate::OrderedSet *enabledTransitions) {
  self->removeConflictingTransitions(enabledTransitions);
}

//  void QScxmlStateMachinePrivate::microstep(const OrderedSet
//      &enabledTransitions)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate9microstepERKNS_10OrderedSetE(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions) {
  self->microstep(*enabledTransitions);
}

//  void QScxmlStateMachinePrivate::exitStates(const OrderedSet
//      &enabledTransitions)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate10exitStatesERKNS_10OrderedSetE(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions) {
  self->exitStates(*enabledTransitions);
}

//  void QScxmlStateMachinePrivate::computeExitSet(const OrderedSet
//      &enabledTransitions, OrderedSet &statesToExit) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate14computeExitSetERKNS_10OrderedSetERS0_(
    const QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions,
    QScxmlStateMachinePrivate::OrderedSet *statesToExit) {
  self->computeExitSet(*enabledTransitions, *statesToExit);
}

//  void QScxmlStateMachinePrivate::executeTransitionContent(const OrderedSet
//      &enabledTransitions)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate24executeTransitionContentERKNS_10OrderedSetE(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions) {
  self->executeTransitionContent(*enabledTransitions);
}

//  void QScxmlStateMachinePrivate::enterStates(const OrderedSet
//      &enabledTransitions)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate11enterStatesERKNS_10OrderedSetE(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions) {
  self->enterStates(*enabledTransitions);
}

//  void QScxmlStateMachinePrivate::computeEntrySet(const OrderedSet
//      &enabledTransitions, OrderedSet *statesToEnter, OrderedSet
//      *statesForDefaultEntry, HistoryContent *defaultHistoryContent) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate15computeEntrySetERKNS_10OrderedSetEPS0_S3_PNS_14HistoryContentE(
    const QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *enabledTransitions,
    QScxmlStateMachinePrivate::OrderedSet *statesToEnter,
    QScxmlStateMachinePrivate::OrderedSet *statesForDefaultEntry,
    QScxmlStateMachinePrivate::HistoryContent *defaultHistoryContent) {
  self->computeEntrySet(
      *enabledTransitions,
      statesToEnter,
      statesForDefaultEntry,
      defaultHistoryContent);
}

//  void QScxmlStateMachinePrivate::addDescendantStatesToEnter(int
//      stateIndex, OrderedSet *statesToEnter, OrderedSet
//      *statesForDefaultEntry, HistoryContent *defaultHistoryContent) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate26addDescendantStatesToEnterEiPNS_10OrderedSetES1_PNS_14HistoryContentE(
    const QScxmlStateMachinePrivate *self,
    int stateIndex,
    QScxmlStateMachinePrivate::OrderedSet *statesToEnter,
    QScxmlStateMachinePrivate::OrderedSet *statesForDefaultEntry,
    QScxmlStateMachinePrivate::HistoryContent *defaultHistoryContent) {
  self->addDescendantStatesToEnter(
      stateIndex,
      statesToEnter,
      statesForDefaultEntry,
      defaultHistoryContent);
}

//  void QScxmlStateMachinePrivate::addAncestorStatesToEnter(int stateIndex,
//      int ancestorIndex, OrderedSet *statesToEnter, OrderedSet
//      *statesForDefaultEntry, HistoryContent *defaultHistoryContent) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate24addAncestorStatesToEnterEiiPNS_10OrderedSetES1_PNS_14HistoryContentE(
    const QScxmlStateMachinePrivate *self,
    int stateIndex,
    int ancestorIndex,
    QScxmlStateMachinePrivate::OrderedSet *statesToEnter,
    QScxmlStateMachinePrivate::OrderedSet *statesForDefaultEntry,
    QScxmlStateMachinePrivate::HistoryContent *defaultHistoryContent) {
  self->addAncestorStatesToEnter(
      stateIndex,
      ancestorIndex,
      statesToEnter,
      statesForDefaultEntry,
      defaultHistoryContent);
}

//  bool QScxmlStateMachinePrivate::hasDescendant(const OrderedSet
//      &statesToEnter, int childIdx) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate13hasDescendantERKNS_10OrderedSetEi(
    const QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *statesToEnter,
    int childIdx) {
  return self->hasDescendant(*statesToEnter, childIdx);
}

//  bool QScxmlStateMachinePrivate::allDescendants(const OrderedSet
//      &statesToEnter, int childdx) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate14allDescendantsERKNS_10OrderedSetEi(
    const QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *statesToEnter,
    int childdx) {
  return self->allDescendants(*statesToEnter, childdx);
}

//  bool QScxmlStateMachinePrivate::isDescendant(int state1, int state2)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate12isDescendantEii(
    const QScxmlStateMachinePrivate *self,
    int state1,
    int state2) {
  return self->isDescendant(state1, state2);
}

//  bool QScxmlStateMachinePrivate::isInFinalState(int stateIndex) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate14isInFinalStateEi(
    const QScxmlStateMachinePrivate *self,
    int stateIndex) {
  return self->isInFinalState(stateIndex);
}

//  int QScxmlStateMachinePrivate::getTransitionDomain(int transitionIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QScxmlStateMachinePrivate19getTransitionDomainEi(
    const QScxmlStateMachinePrivate *self,
    int transitionIndex) {
  return self->getTransitionDomain(transitionIndex);
}

//  int QScxmlStateMachinePrivate::findLCCA(OrderedSet &&states) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QScxmlStateMachinePrivate8findLCCAEONS_10OrderedSetE(
    const QScxmlStateMachinePrivate *self,
    QScxmlStateMachinePrivate::OrderedSet *states) {
  return self->findLCCA(std::move(*states));
}

//  void QScxmlStateMachinePrivate::getEffectiveTargetStates(OrderedSet
//      *targets, int transitionIndex) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate24getEffectiveTargetStatesEPNS_10OrderedSetEi(
    const QScxmlStateMachinePrivate *self,
    QScxmlStateMachinePrivate::OrderedSet *targets,
    int transitionIndex) {
  self->getEffectiveTargetStates(targets, transitionIndex);
}

//  void QScxmlStateMachinePrivate::isInitializedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate20isInitializedChangedEv(
    QScxmlStateMachinePrivate *self) {
  self->isInitializedChanged();
}

//  void QScxmlStateMachinePrivate::initialValuesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate20initialValuesChangedEv(
    QScxmlStateMachinePrivate *self) {
  self->initialValuesChanged();
}

//  void QScxmlStateMachinePrivate::loaderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate13loaderChangedEv(
    QScxmlStateMachinePrivate *self) {
  self->loaderChanged();
}

//  void QScxmlStateMachinePrivate::setDataModel(QScxmlDataModel *loader)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate12setDataModelEP15QScxmlDataModel(
    QScxmlStateMachinePrivate *self,
    QScxmlDataModel *loader) {
  self->setDataModel(loader);
}

//  void QScxmlStateMachinePrivate::setTableData(QScxmlTableData *tableData)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate12setTableDataEP15QScxmlTableData(
    QScxmlStateMachinePrivate *self,
    QScxmlTableData *tableData) {
  self->setTableData(tableData);
}

//  bool QScxmlStateMachinePrivate::isRunnable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate10isRunnableEv(
    const QScxmlStateMachinePrivate *self) {
  return self->isRunnable();
}

//  bool QScxmlStateMachinePrivate::isPaused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate8isPausedEv(
    const QScxmlStateMachinePrivate *self) {
  return self->isPaused();
}

//  bool QScxmlStateMachinePrivate::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate10isFinishedEv(
    const QScxmlStateMachinePrivate *self) {
  return self->isFinished();
}

//  QList<QScxmlInvokableService*>
//      QScxmlStateMachinePrivate::invokedServicesActualCalculation() const
extern "C" Q_DECL_EXPORT
QList<QScxmlInvokableService *> *ritual_ZNK25QScxmlStateMachinePrivate32invokedServicesActualCalculationEv(
    const QScxmlStateMachinePrivate *self) {
  return new QList<QScxmlInvokableService *>(
      self->invokedServicesActualCalculation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/QtScxml>
#include <QtScxml/private/qscxmlcompiler_p.h>

//  reads the data member QString QScxmlStateMachinePrivate::m_sessionId
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QScxmlStateMachinePrivate11m_sessionId(
    QScxmlStateMachinePrivate *self) {
  return new QString(self->m_sessionId);
}

//  writes the data member QString QScxmlStateMachinePrivate::m_sessionId
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate11m_sessionId(
    QScxmlStateMachinePrivate *self,
    const QString *value) {
  self->m_sessionId = *value;
}

//  reads the data member bool QScxmlStateMachinePrivate::m_isInvoked
extern "C" Q_DECL_EXPORT
bool ritual_get_25QScxmlStateMachinePrivate11m_isInvoked(
    QScxmlStateMachinePrivate *self) {
  return self->m_isInvoked;
}

//  writes the data member bool QScxmlStateMachinePrivate::m_isInvoked
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate11m_isInvoked(
    QScxmlStateMachinePrivate *self,
    bool value) {
  self->m_isInvoked = value;
}

//  reads the data member bool
//      QScxmlStateMachinePrivate::m_isProcessingEvents
extern "C" Q_DECL_EXPORT
bool ritual_get_25QScxmlStateMachinePrivate20m_isProcessingEvents(
    QScxmlStateMachinePrivate *self) {
  return self->m_isProcessingEvents;
}

//  writes the data member bool
//      QScxmlStateMachinePrivate::m_isProcessingEvents
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate20m_isProcessingEvents(
    QScxmlStateMachinePrivate *self,
    bool value) {
  self->m_isProcessingEvents = value;
}

//  reads the data member QScxmlCompilerPrivate::DefaultLoader
//      QScxmlStateMachinePrivate::m_defaultLoader
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::DefaultLoader *ritual_get_25QScxmlStateMachinePrivate15m_defaultLoader(
    QScxmlStateMachinePrivate *self) {
  return &self->m_defaultLoader;
}

//  writes the data member QScxmlCompilerPrivate::DefaultLoader
//      QScxmlStateMachinePrivate::m_defaultLoader
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate15m_defaultLoader(
    QScxmlStateMachinePrivate *self,
    const QScxmlCompilerPrivate::DefaultLoader *value) {
  self->m_defaultLoader = *value;
}

//  reads the data member QScxmlExecutionEngine *
//      QScxmlStateMachinePrivate::m_executionEngine
extern "C" Q_DECL_EXPORT
QScxmlExecutionEngine *ritual_get_25QScxmlStateMachinePrivate17m_executionEngine(
    QScxmlStateMachinePrivate *self) {
  return self->m_executionEngine;
}

//  writes the data member QScxmlExecutionEngine *
//      QScxmlStateMachinePrivate::m_executionEngine
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate17m_executionEngine(
    QScxmlStateMachinePrivate *self,
    QScxmlExecutionEngine *value) {
  self->m_executionEngine = value;
}

//  reads the data member const StateTable *
//      QScxmlStateMachinePrivate::m_stateTable
extern "C" Q_DECL_EXPORT
const QScxmlStateMachinePrivate::StateTable *ritual_get_25QScxmlStateMachinePrivate12m_stateTable(
    QScxmlStateMachinePrivate *self) {
  return self->m_stateTable;
}

//  writes the data member const StateTable *
//      QScxmlStateMachinePrivate::m_stateTable
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate12m_stateTable(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::StateTable *value) {
  self->m_stateTable = value;
}

//  reads the data member QScxmlStateMachine *
//      QScxmlStateMachinePrivate::m_parentStateMachine
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_get_25QScxmlStateMachinePrivate20m_parentStateMachine(
    QScxmlStateMachinePrivate *self) {
  return self->m_parentStateMachine;
}

//  writes the data member QScxmlStateMachine *
//      QScxmlStateMachinePrivate::m_parentStateMachine
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate20m_parentStateMachine(
    QScxmlStateMachinePrivate *self,
    QScxmlStateMachine *value) {
  self->m_parentStateMachine = value;
}

//  reads the data member const QMetaObject *
//      QScxmlStateMachinePrivate::m_metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_25QScxmlStateMachinePrivate12m_metaObject(
    QScxmlStateMachinePrivate *self) {
  return self->m_metaObject;
}

//  writes the data member const QMetaObject *
//      QScxmlStateMachinePrivate::m_metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate12m_metaObject(
    QScxmlStateMachinePrivate *self,
    const QMetaObject *value) {
  self->m_metaObject = value;
}

//  reads the data member OrderedSet
//      QScxmlStateMachinePrivate::m_configuration
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::OrderedSet *ritual_get_25QScxmlStateMachinePrivate15m_configuration(
    QScxmlStateMachinePrivate *self) {
  return &self->m_configuration;
}

//  writes the data member OrderedSet
//      QScxmlStateMachinePrivate::m_configuration
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate15m_configuration(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::OrderedSet *value) {
  self->m_configuration = *value;
}

//  reads the data member Queue QScxmlStateMachinePrivate::m_internalQueue
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::Queue *ritual_get_25QScxmlStateMachinePrivate15m_internalQueue(
    QScxmlStateMachinePrivate *self) {
  return &self->m_internalQueue;
}

//  writes the data member Queue QScxmlStateMachinePrivate::m_internalQueue
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate15m_internalQueue(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::Queue *value) {
  self->m_internalQueue = *value;
}

//  reads the data member Queue QScxmlStateMachinePrivate::m_externalQueue
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::Queue *ritual_get_25QScxmlStateMachinePrivate15m_externalQueue(
    QScxmlStateMachinePrivate *self) {
  return &self->m_externalQueue;
}

//  writes the data member Queue QScxmlStateMachinePrivate::m_externalQueue
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate15m_externalQueue(
    QScxmlStateMachinePrivate *self,
    const QScxmlStateMachinePrivate::Queue *value) {
  self->m_externalQueue = *value;
}

//  reads the data member QScxmlInternal::StateMachineInfoProxy *
//      QScxmlStateMachinePrivate::m_infoSignalProxy
extern "C" Q_DECL_EXPORT
QScxmlInternal::StateMachineInfoProxy *ritual_get_25QScxmlStateMachinePrivate17m_infoSignalProxy(
    QScxmlStateMachinePrivate *self) {
  return self->m_infoSignalProxy;
}

//  writes the data member QScxmlInternal::StateMachineInfoProxy *
//      QScxmlStateMachinePrivate::m_infoSignalProxy
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate17m_infoSignalProxy(
    QScxmlStateMachinePrivate *self,
    QScxmlInternal::StateMachineInfoProxy *value) {
  self->m_infoSignalProxy = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  size_t QScxmlStateMachinePrivate::_qt_property_m_isInitialized_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate35_qt_property_m_isInitialized_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_isInitialized_offset();
}

//  size_t QScxmlStateMachinePrivate::_qt_property_m_initialValues_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate35_qt_property_m_initialValues_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_initialValues_offset();
}

//  size_t QScxmlStateMachinePrivate::_qt_property_m_loader_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate28_qt_property_m_loader_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_loader_offset();
}

//  size_t QScxmlStateMachinePrivate::_qt_property_m_dataModel_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate31_qt_property_m_dataModel_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_dataModel_offset();
}

//  size_t QScxmlStateMachinePrivate::_qt_property_m_tableData_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate31_qt_property_m_tableData_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_tableData_offset();
}

//  size_t QScxmlStateMachinePrivate::_qt_property_m_invokedServicesComputedP
//      roperty_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QScxmlStateMachinePrivate53_qt_property_m_invokedServicesComputedProperty_offsetEv() {
  return QScxmlStateMachinePrivate::_qt_property_m_invokedServicesComputedProperty_offset();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QStringList QScxmlStateMachinePrivate::stateNames(const std::vector<int>
//      &stateIndexes) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK25QScxmlStateMachinePrivate10stateNamesERKSt6vectorIiSaIiEE(
    const QScxmlStateMachinePrivate *self,
    const std::vector<int> *stateIndexes) {
  return new QList<QString>(self->stateNames(*stateIndexes));
}

//  std::vector<int> QScxmlStateMachinePrivate::historyStates(int stateIdx)
//      const
extern "C" Q_DECL_EXPORT
std::vector<int> *ritual_ZNK25QScxmlStateMachinePrivate13historyStatesEi(
    const QScxmlStateMachinePrivate *self,
    int stateIdx) {
  return new std::vector<int>(self->historyStates(stateIdx));
}

//  void QScxmlStateMachinePrivate::selectTransitions(OrderedSet
//      &enabledTransitions, const std::vector<int> &configInDocumentOrder,
//      QScxmlEvent *event) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate17selectTransitionsERNS_10OrderedSetERKSt6vectorIiSaIiEEP11QScxmlEvent(
    const QScxmlStateMachinePrivate *self,
    QScxmlStateMachinePrivate::OrderedSet *enabledTransitions,
    const std::vector<int> *configInDocumentOrder,
    QScxmlEvent *event) {
  self->selectTransitions(
      *enabledTransitions,
      *configInDocumentOrder,
      event);
}

//  void QScxmlStateMachinePrivate::getProperAncestors(std::vector<int>
//      *ancestors, int state1, int state2) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QScxmlStateMachinePrivate18getProperAncestorsEPSt6vectorIiSaIiEEii(
    const QScxmlStateMachinePrivate *self,
    std::vector<int> *ancestors,
    int state1,
    int state2) {
  self->getProperAncestors(ancestors, state1, state2);
}

//  bool QScxmlStateMachinePrivate::allInFinalStates(const std::vector<int>
//      &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate16allInFinalStatesERKSt6vectorIiSaIiEE(
    const QScxmlStateMachinePrivate *self,
    const std::vector<int> *states) {
  return self->allInFinalStates(*states);
}

//  bool QScxmlStateMachinePrivate::someInFinalStates(const std::vector<int>
//      &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate17someInFinalStatesERKSt6vectorIiSaIiEE(
    const QScxmlStateMachinePrivate *self,
    const std::vector<int> *states) {
  return self->someInFinalStates(*states);
}

//  reads the data member QSet<int>
//      QScxmlStateMachinePrivate::m_statesToInvoke
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_25QScxmlStateMachinePrivate16m_statesToInvoke(
    QScxmlStateMachinePrivate *self) {
  return &self->m_statesToInvoke;
}

//  writes the data member QSet<int>
//      QScxmlStateMachinePrivate::m_statesToInvoke
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate16m_statesToInvoke(
    QScxmlStateMachinePrivate *self,
    const QSet<int> *value) {
  self->m_statesToInvoke = *value;
}

//  reads the data member QHash<int, int>
//      QScxmlStateMachinePrivate::m_stateIndexToSignalIndex
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_get_25QScxmlStateMachinePrivate25m_stateIndexToSignalIndex(
    QScxmlStateMachinePrivate *self) {
  return &self->m_stateIndexToSignalIndex;
}

//  writes the data member QHash<int, int>
//      QScxmlStateMachinePrivate::m_stateIndexToSignalIndex
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate25m_stateIndexToSignalIndex(
    QScxmlStateMachinePrivate *self,
    const QHash<int, int> *value) {
  self->m_stateIndexToSignalIndex = *value;
}

//  a std::vector<int> a ritual of QScxmlStateMachinePrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachinePrivate__std_vector_int(
    std::vector<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachinePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachinePrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachinePrivate>());
}
