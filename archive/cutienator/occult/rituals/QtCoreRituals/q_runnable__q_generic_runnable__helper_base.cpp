//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qrunnable.h>

//  QRunnable::QGenericRunnable::HelperBase::HelperBase(OpFn f)
extern "C" Q_DECL_EXPORT
QRunnable::QGenericRunnable::HelperBase *ritual_ZN9QRunnable16QGenericRunnable10HelperBaseC1EPFPvNS1_2OpEPS1_S2_E(
    void *f) {
  return new QRunnable::QGenericRunnable::HelperBase(
      reinterpret_cast<QRunnable::QGenericRunnable::HelperBase::OpFn>(f));
}

//  QRunnable::QGenericRunnable::HelperBase::~HelperBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable16QGenericRunnable10HelperBaseD1Ev(
    QRunnable::QGenericRunnable::HelperBase *self) {
  delete self;
}

//  void QRunnable::QGenericRunnable::HelperBase::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable16QGenericRunnable10HelperBase3runEv(
    QRunnable::QGenericRunnable::HelperBase *self) {
  self->run();
}

//  void QRunnable::QGenericRunnable::HelperBase::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable16QGenericRunnable10HelperBase7destroyEv(
    QRunnable::QGenericRunnable::HelperBase *self) {
  self->destroy();
}

//  reads the data member OpFn QRunnable::QGenericRunnable::HelperBase::fn
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRunnable16QGenericRunnable10HelperBase2fn(
    QRunnable::QGenericRunnable::HelperBase *self) {
  return reinterpret_cast<void *>(self->fn);
}

//  writes the data member OpFn QRunnable::QGenericRunnable::HelperBase::fn
extern "C" Q_DECL_EXPORT
void ritual_set_9QRunnable16QGenericRunnable10HelperBase2fn(
    QRunnable::QGenericRunnable::HelperBase *self,
    void *value) {
  self->fn = reinterpret_cast<QRunnable::QGenericRunnable::HelperBase::OpFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRunnable::QGenericRunnable::HelperBase, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRunnable_QGenericRunnable_HelperBase() {
  return new QMetaType(QMetaType::fromType<QRunnable::QGenericRunnable::HelperBase>());
}
