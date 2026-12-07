//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetaobject.h>

//  uint QMetaMethod::Data::name() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data4nameEv(const QMetaMethod::Data *self) {
  return self->name();
}

//  uint QMetaMethod::Data::argc() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data4argcEv(const QMetaMethod::Data *self) {
  return self->argc();
}

//  uint QMetaMethod::Data::parameters() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data10parametersEv(
    const QMetaMethod::Data *self) {
  return self->parameters();
}

//  uint QMetaMethod::Data::tag() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data3tagEv(const QMetaMethod::Data *self) {
  return self->tag();
}

//  uint QMetaMethod::Data::flags() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data5flagsEv(const QMetaMethod::Data *self) {
  return self->flags();
}

//  uint QMetaMethod::Data::metaTypeOffset() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QMetaMethod4Data14metaTypeOffsetEv(
    const QMetaMethod::Data *self) {
  return self->metaTypeOffset();
}

//  bool QMetaMethod::Data::operator==(const Data &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMetaMethod4DataeqERKS0_(
    const QMetaMethod::Data *self,
    const QMetaMethod::Data *other) {
  return self->operator==(*other);
}

//  QMetaMethod::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaMethod::Data *ritual_ZN11QMetaMethod4DataC1Ev() {
  return new QMetaMethod::Data();
}

//  reads the data member const uint * QMetaMethod::Data::d
extern "C" Q_DECL_EXPORT
const uint *ritual_get_11QMetaMethod4Data1d(QMetaMethod::Data *self) {
  return self->d;
}

//  writes the data member const uint * QMetaMethod::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaMethod4Data1d(
    QMetaMethod::Data *self,
    const uint *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMetaMethod::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaMethod4DataD1Ev(QMetaMethod::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaMethod::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethod_Data() {
  return new QMetaType(QMetaType::fromType<QMetaMethod::Data>());
}
