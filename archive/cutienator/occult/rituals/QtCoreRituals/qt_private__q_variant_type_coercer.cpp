//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

//  const void *QtPrivate::QVariantTypeCoercer::convert(const QVariant
//      &value, const QMetaType &type)
extern "C" Q_DECL_EXPORT
const void *ritual_ZN9QtPrivate19QVariantTypeCoercer7convertERK8QVariantRK9QMetaType(
    QtPrivate::QVariantTypeCoercer *self,
    const QVariant *value,
    const QMetaType *type) {
  return self->convert(*value, *type);
}

//  const void *QtPrivate::QVariantTypeCoercer::coerce(const QVariant &value,
//      const QMetaType &type)
extern "C" Q_DECL_EXPORT
const void *ritual_ZN9QtPrivate19QVariantTypeCoercer6coerceERK8QVariantRK9QMetaType(
    QtPrivate::QVariantTypeCoercer *self,
    const QVariant *value,
    const QMetaType *type) {
  return self->coerce(*value, *type);
}

//  QtPrivate::QVariantTypeCoercer::~QVariantTypeCoercer()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate19QVariantTypeCoercerD1Ev(
    QtPrivate::QVariantTypeCoercer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer()
extern "C" Q_DECL_EXPORT
QtPrivate::QVariantTypeCoercer *ritual_ZN9QtPrivate19QVariantTypeCoercerC1Ev() {
  return new QtPrivate::QVariantTypeCoercer();
}

//  QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer(const
//      QtPrivate::QVariantTypeCoercer &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QVariantTypeCoercer *ritual_ZN9QtPrivate19QVariantTypeCoercerC1ERKS0_(
    const QtPrivate::QVariantTypeCoercer *other) {
  return new QtPrivate::QVariantTypeCoercer(*other);
}

//  reads the data member QVariant QtPrivate::QVariantTypeCoercer::converted
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_9QtPrivate19QVariantTypeCoercer9converted(
    QtPrivate::QVariantTypeCoercer *self) {
  return &self->converted;
}

//  writes the data member QVariant QtPrivate::QVariantTypeCoercer::converted
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate19QVariantTypeCoercer9converted(
    QtPrivate::QVariantTypeCoercer *self,
    const QVariant *value) {
  self->converted = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QtPrivate::QVariantTypeCoercer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QVariantTypeCoercer() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QVariantTypeCoercer>());
}
