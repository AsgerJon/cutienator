//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/hpacktable_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/hpacktable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  HPack::HeaderField::HeaderField()
extern "C" Q_DECL_EXPORT
HPack::HeaderField *ritual_ZN5HPack11HeaderFieldC1Ev() {
  return new HPack::HeaderField();
}

//  HPack::HeaderField::HeaderField(const QByteArray &n, const QByteArray &v)
extern "C" Q_DECL_EXPORT
HPack::HeaderField *ritual_ZN5HPack11HeaderFieldC1ERK10QByteArrayS3_(
    const QByteArray *n,
    const QByteArray *v) {
  return new HPack::HeaderField(*n, *v);
}

//  bool HPack::HeaderField::operator==(const HeaderField &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5HPack11HeaderFieldeqERKS0_(
    const HPack::HeaderField *self,
    const HPack::HeaderField *rhs) {
  return self->operator==(*rhs);
}

//  HPack::HeaderField::~HeaderField()
extern "C" Q_DECL_EXPORT
void ritual_ZN5HPack11HeaderFieldD1Ev(HPack::HeaderField *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  HPack::HeaderField::HeaderField(const HPack::HeaderField &other)
extern "C" Q_DECL_EXPORT
HPack::HeaderField *ritual_ZN5HPack11HeaderFieldC1ERKS0_(
    const HPack::HeaderField *other) {
  return new HPack::HeaderField(*other);
}

//  reads the data member QByteArray HPack::HeaderField::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_5HPack11HeaderField4name(HPack::HeaderField *self) {
  return &self->name;
}

//  writes the data member QByteArray HPack::HeaderField::name
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack11HeaderField4name(
    HPack::HeaderField *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray HPack::HeaderField::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_5HPack11HeaderField5value(HPack::HeaderField *self) {
  return &self->value;
}

//  writes the data member QByteArray HPack::HeaderField::value
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack11HeaderField5value(
    HPack::HeaderField *self,
    const QByteArray *value) {
  self->value = *value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of HPack::HeaderField, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HPack_HeaderField() {
  return new QMetaType(QMetaType::fromType<HPack::HeaderField>());
}

#endif  // QT_CONFIG(http)
