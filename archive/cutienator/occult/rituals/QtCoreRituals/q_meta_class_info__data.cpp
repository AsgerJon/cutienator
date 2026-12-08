//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetaobject.h>

//  uint QMetaClassInfo::Data::name() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK14QMetaClassInfo4Data4nameEv(
    const QMetaClassInfo::Data *self) {
  return self->name();
}

//  uint QMetaClassInfo::Data::value() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK14QMetaClassInfo4Data5valueEv(
    const QMetaClassInfo::Data *self) {
  return self->value();
}

//  QMetaClassInfo::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaClassInfo::Data *ritual_ZN14QMetaClassInfo4DataC1Ev() {
  return new QMetaClassInfo::Data();
}

//  reads the data member const uint * QMetaClassInfo::Data::d
extern "C" Q_DECL_EXPORT
const uint *ritual_get_14QMetaClassInfo4Data1d(QMetaClassInfo::Data *self) {
  return self->d;
}

//  writes the data member const uint * QMetaClassInfo::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaClassInfo4Data1d(
    QMetaClassInfo::Data *self,
    const uint *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMetaClassInfo::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMetaClassInfo4DataD1Ev(QMetaClassInfo::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaClassInfo::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaClassInfo_Data() {
  return new QMetaType(QMetaType::fromType<QMetaClassInfo::Data>());
}
