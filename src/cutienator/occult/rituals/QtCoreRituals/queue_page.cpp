//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qthreadpool_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qthreadpool_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QueuePage::QueuePage(QRunnable *runnable, int pri)
extern "C" Q_DECL_EXPORT
QueuePage *ritual_ZN9QueuePageC1EP9QRunnablei(QRunnable *runnable, int pri) {
  return new QueuePage(runnable, pri);
}

//  bool QueuePage::isFull()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QueuePage6isFullEv(QueuePage *self) {
  return self->isFull();
}

//  bool QueuePage::isFinished()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QueuePage10isFinishedEv(QueuePage *self) {
  return self->isFinished();
}

//  void QueuePage::push(QRunnable *runnable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QueuePage4pushEP9QRunnable(
    QueuePage *self,
    QRunnable *runnable) {
  self->push(runnable);
}

//  void QueuePage::skipToNextOrEnd()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QueuePage15skipToNextOrEndEv(QueuePage *self) {
  self->skipToNextOrEnd();
}

//  QRunnable *QueuePage::first()
extern "C" Q_DECL_EXPORT
QRunnable *ritual_ZN9QueuePage5firstEv(QueuePage *self) {
  return self->first();
}

//  QRunnable *QueuePage::pop()
extern "C" Q_DECL_EXPORT
QRunnable *ritual_ZN9QueuePage3popEv(QueuePage *self) {
  return self->pop();
}

//  bool QueuePage::tryTake(QRunnable *runnable)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QueuePage7tryTakeEP9QRunnable(
    QueuePage *self,
    QRunnable *runnable) {
  return self->tryTake(runnable);
}

//  int QueuePage::priority() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QueuePage8priorityEv(const QueuePage *self) {
  return self->priority();
}

//  QueuePage::~QueuePage()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QueuePageD1Ev(QueuePage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QueuePage::QueuePage(const QueuePage &other)
extern "C" Q_DECL_EXPORT
QueuePage *ritual_ZN9QueuePageC1ERKS_(const QueuePage *other) {
  return new QueuePage(*other);
}

//  reads the data member int QueuePage::m_priority
extern "C" Q_DECL_EXPORT
int ritual_get_9QueuePage10m_priority(QueuePage *self) {
  return self->m_priority;
}

//  writes the data member int QueuePage::m_priority
extern "C" Q_DECL_EXPORT
void ritual_set_9QueuePage10m_priority(QueuePage *self, int value) {
  self->m_priority = value;
}

//  reads the data member int QueuePage::m_firstIndex
extern "C" Q_DECL_EXPORT
int ritual_get_9QueuePage12m_firstIndex(QueuePage *self) {
  return self->m_firstIndex;
}

//  writes the data member int QueuePage::m_firstIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9QueuePage12m_firstIndex(QueuePage *self, int value) {
  self->m_firstIndex = value;
}

//  reads the data member int QueuePage::m_lastIndex
extern "C" Q_DECL_EXPORT
int ritual_get_9QueuePage11m_lastIndex(QueuePage *self) {
  return self->m_lastIndex;
}

//  writes the data member int QueuePage::m_lastIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9QueuePage11m_lastIndex(QueuePage *self, int value) {
  self->m_lastIndex = value;
}

//  QList<QueuePage *>::QList()
extern "C" Q_DECL_EXPORT
QList<QueuePage *> *ritual_list_make_QueuePage_ptr() {
  return new QList<QueuePage *>();
}

//  void QList<QueuePage *>::append(const QueuePage * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QueuePage_ptr(
    QList<QueuePage *> *self,
    QueuePage *element) {
  self->append(element);
}

//  qsizetype QList<QueuePage *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QueuePage_ptr(const QList<QueuePage *> *self) {
  return self->size();
}

//  const QueuePage * &QList<QueuePage *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QueuePage *ritual_list_at_QueuePage_ptr(
    const QList<QueuePage *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QueuePage *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QueuePage_ptr(QList<QueuePage *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QueuePage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QueuePage() {
  return new QMetaType(QMetaType::fromType<QueuePage>());
}

//  the QMetaType of QList<QueuePage *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QueuePage_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QueuePage *>>());
}

//  the QMetaSequence of QList<QueuePage *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QueuePage_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QueuePage *>>());
}
