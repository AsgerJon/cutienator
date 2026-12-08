//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Base *QBinaryJsonPrivate::Header::root()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Base *ritual_ZN18QBinaryJsonPrivate6Header4rootEv(
    QBinaryJsonPrivate::Header *self) {
  return self->root();
}

//  const Base *QBinaryJsonPrivate::Header::root() const
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Base *ritual_ZNK18QBinaryJsonPrivate6Header4rootEv(
    const QBinaryJsonPrivate::Header *self) {
  return self->root();
}

//  QBinaryJsonPrivate::Header::~Header()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate6HeaderD1Ev(
    QBinaryJsonPrivate::Header *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Header::Header()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Header *ritual_ZN18QBinaryJsonPrivate6HeaderC1Ev() {
  return new QBinaryJsonPrivate::Header();
}

//  QBinaryJsonPrivate::Header::Header(const QBinaryJsonPrivate::Header
//      &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Header *ritual_ZN18QBinaryJsonPrivate6HeaderC1ERKS0_(
    const QBinaryJsonPrivate::Header *other) {
  return new QBinaryJsonPrivate::Header(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Header, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Header() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Header>());
}
