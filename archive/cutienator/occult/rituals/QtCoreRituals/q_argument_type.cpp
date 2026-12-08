//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmetaobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qbytearrayview.h>

//  QArgumentType::QArgumentType()
extern "C" Q_DECL_EXPORT
QArgumentType *ritual_ZN13QArgumentTypeC1Ev() {
  return new QArgumentType();
}

//  QArgumentType::QArgumentType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QArgumentType *ritual_ZN13QArgumentTypeC1E9QMetaType(
    const QMetaType *metaType) {
  return new QArgumentType(*metaType);
}

//  QMetaType QArgumentType::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK13QArgumentType8metaTypeEv(const QArgumentType *self) {
  return new QMetaType(self->metaType());
}

//  QByteArrayView QArgumentType::name() const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK13QArgumentType4nameEv(const QArgumentType *self) {
  return new QByteArrayView(self->name());
}

//  bool operator==(const QArgumentType &lhs, const QArgumentType &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK13QArgumentTypeS1_(
    const QArgumentType *lhs,
    const QArgumentType *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QArgumentType &lhs, const QArgumentType &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK13QArgumentTypeS1_(
    const QArgumentType *lhs,
    const QArgumentType *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QArgumentType::~QArgumentType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QArgumentTypeD1Ev(QArgumentType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QArgumentType::QArgumentType(const QArgumentType &other)
extern "C" Q_DECL_EXPORT
QArgumentType *ritual_ZN13QArgumentTypeC1ERKS_(const QArgumentType *other) {
  return new QArgumentType(*other);
}

//  reads the data member QMetaType QArgumentType::_metaType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_13QArgumentType9_metaType(QArgumentType *self) {
  return &self->_metaType;
}

//  writes the data member QMetaType QArgumentType::_metaType
extern "C" Q_DECL_EXPORT
void ritual_set_13QArgumentType9_metaType(
    QArgumentType *self,
    const QMetaType *value) {
  self->_metaType = *value;
}

//  reads the data member QByteArrayView QArgumentType::_name
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_get_13QArgumentType5_name(QArgumentType *self) {
  return &self->_name;
}

//  writes the data member QByteArrayView QArgumentType::_name
extern "C" Q_DECL_EXPORT
void ritual_set_13QArgumentType5_name(
    QArgumentType *self,
    const QByteArrayView *value) {
  self->_name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QArgumentType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QArgumentType() {
  return new QMetaType(QMetaType::fromType<QArgumentType>());
}
