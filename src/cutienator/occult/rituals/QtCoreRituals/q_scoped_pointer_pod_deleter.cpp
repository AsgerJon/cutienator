//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qscopedpointer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qscopedpointer.h>

//  void QScopedPointerPodDeleter::cleanup(void *pointer)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScopedPointerPodDeleter7cleanupEPv(void *pointer) {
  QScopedPointerPodDeleter::cleanup(pointer);
}

//  void QScopedPointerPodDeleter::operator()(void *pointer) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK24QScopedPointerPodDeleterclEPv(
    const QScopedPointerPodDeleter *self,
    void *pointer) {
  self->operator()(pointer);
}

//  QScopedPointerPodDeleter::~QScopedPointerPodDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScopedPointerPodDeleterD1Ev(
    QScopedPointerPodDeleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScopedPointerPodDeleter::QScopedPointerPodDeleter()
extern "C" Q_DECL_EXPORT
QScopedPointerPodDeleter *ritual_ZN24QScopedPointerPodDeleterC1Ev() {
  return new QScopedPointerPodDeleter();
}

//  QScopedPointerPodDeleter::QScopedPointerPodDeleter(const
//      QScopedPointerPodDeleter &other)
extern "C" Q_DECL_EXPORT
QScopedPointerPodDeleter *ritual_ZN24QScopedPointerPodDeleterC1ERKS_(
    const QScopedPointerPodDeleter *other) {
  return new QScopedPointerPodDeleter(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScopedPointerPodDeleter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScopedPointerPodDeleter() {
  return new QMetaType(QMetaType::fromType<QScopedPointerPodDeleter>());
}
