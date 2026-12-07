//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvarlengtharray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qvarlengtharray.h>

//  void QVLABaseBase::free_deleter::operator()(void *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QVLABaseBase12free_deleterclEPv(
    const QVLABaseBase::free_deleter *self,
    void *p) {
  self->operator()(p);
}

//  QVLABaseBase::free_deleter::free_deleter()
extern "C" Q_DECL_EXPORT
QVLABaseBase::free_deleter *ritual_ZN12QVLABaseBase12free_deleterC1Ev() {
  return new QVLABaseBase::free_deleter();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVLABaseBase::free_deleter::~free_deleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVLABaseBase12free_deleterD1Ev(
    QVLABaseBase::free_deleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVLABaseBase::free_deleter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVLABaseBase_free_deleter() {
  return new QMetaType(QMetaType::fromType<QVLABaseBase::free_deleter>());
}
