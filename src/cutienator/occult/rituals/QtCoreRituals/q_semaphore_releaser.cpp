//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsemaphore.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qsemaphore.h>

//  QSemaphoreReleaser::QSemaphoreReleaser()
extern "C" Q_DECL_EXPORT
QSemaphoreReleaser *ritual_ZN18QSemaphoreReleaserC1Ev() {
  return new QSemaphoreReleaser();
}

//  QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore &sem, int n)
extern "C" Q_DECL_EXPORT
QSemaphoreReleaser *ritual_ZN18QSemaphoreReleaserC1ER10QSemaphorei(
    QSemaphore *sem,
    int n) {
  return new QSemaphoreReleaser(*sem, n);
}

//  QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore *sem, int n)
extern "C" Q_DECL_EXPORT
QSemaphoreReleaser *ritual_ZN18QSemaphoreReleaserC1EP10QSemaphorei(
    QSemaphore *sem,
    int n) {
  return new QSemaphoreReleaser(sem, n);
}

//  QSemaphoreReleaser::QSemaphoreReleaser(QSemaphoreReleaser &&other)
extern "C" Q_DECL_EXPORT
QSemaphoreReleaser *ritual_ZN18QSemaphoreReleaserC1EOS_(
    QSemaphoreReleaser *other) {
  return new QSemaphoreReleaser(std::move(*other));
}

//  QSemaphoreReleaser &QSemaphoreReleaser::operator=(QSemaphoreReleaser
//      &&other)
extern "C" Q_DECL_EXPORT
QSemaphoreReleaser *ritual_ZN18QSemaphoreReleaseraSEOS_(
    QSemaphoreReleaser *self,
    QSemaphoreReleaser *other) {
  return &(self->operator=(std::move(*other)));
}

//  QSemaphoreReleaser::~QSemaphoreReleaser()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSemaphoreReleaserD1Ev(QSemaphoreReleaser *self) {
  delete self;
}

//  void QSemaphoreReleaser::swap(QSemaphoreReleaser &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSemaphoreReleaser4swapERS_(
    QSemaphoreReleaser *self,
    QSemaphoreReleaser *other) {
  self->swap(*other);
}

//  QSemaphore *QSemaphoreReleaser::semaphore() const
extern "C" Q_DECL_EXPORT
QSemaphore *ritual_ZNK18QSemaphoreReleaser9semaphoreEv(
    const QSemaphoreReleaser *self) {
  return self->semaphore();
}

//  QSemaphore *QSemaphoreReleaser::cancel()
extern "C" Q_DECL_EXPORT
QSemaphore *ritual_ZN18QSemaphoreReleaser6cancelEv(
    QSemaphoreReleaser *self) {
  return self->cancel();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSemaphore * QSemaphoreReleaser::m_sem
extern "C" Q_DECL_EXPORT
QSemaphore *ritual_get_18QSemaphoreReleaser5m_sem(QSemaphoreReleaser *self) {
  return self->m_sem;
}

//  writes the data member QSemaphore * QSemaphoreReleaser::m_sem
extern "C" Q_DECL_EXPORT
void ritual_set_18QSemaphoreReleaser5m_sem(
    QSemaphoreReleaser *self,
    QSemaphore *value) {
  self->m_sem = value;
}

//  reads the data member int QSemaphoreReleaser::m_n
extern "C" Q_DECL_EXPORT
int ritual_get_18QSemaphoreReleaser3m_n(QSemaphoreReleaser *self) {
  return self->m_n;
}

//  writes the data member int QSemaphoreReleaser::m_n
extern "C" Q_DECL_EXPORT
void ritual_set_18QSemaphoreReleaser3m_n(
    QSemaphoreReleaser *self,
    int value) {
  self->m_n = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSemaphoreReleaser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSemaphoreReleaser() {
  return new QMetaType(QMetaType::fromType<QSemaphoreReleaser>());
}
