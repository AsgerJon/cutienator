//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbytearraymatcher.h>

//  QStaticByteArrayMatcherBase::Skiptable::Skiptable()
extern "C" Q_DECL_EXPORT
QStaticByteArrayMatcherBase::Skiptable *ritual_ZN27QStaticByteArrayMatcherBase9SkiptableC1Ev() {
  return new QStaticByteArrayMatcherBase::Skiptable();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStaticByteArrayMatcherBase::Skiptable::~Skiptable()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QStaticByteArrayMatcherBase9SkiptableD1Ev(
    QStaticByteArrayMatcherBase::Skiptable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStaticByteArrayMatcherBase::Skiptable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticByteArrayMatcherBase_Skiptable() {
  return new QMetaType(QMetaType::fromType<QStaticByteArrayMatcherBase::Skiptable>());
}
