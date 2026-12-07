//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhostaddress.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, rituals for functions the generator leaves out: 1. Kept as it is
//  when the generator runs again.
#include <QtNetwork/qhostaddress.h>

//  quint8 QIPv6Address::operator[](int index) const
extern "C" Q_DECL_EXPORT
quint8 ritual_ZNK12QIPv6AddressixEi(const QIPv6Address *self, int index) {
  return self->operator[](index);
}

//  QIPv6Address::~QIPv6Address()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIPv6AddressD1Ev(QIPv6Address *self) {
  delete self;
}

//  quint8 &QIPv6Address::operator[](int index)
extern "C" Q_DECL_EXPORT
quint8 *ritual_ZN12QIPv6AddressixEi(
    QIPv6Address *self,
    int index) {
  return &((*self)[index]);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIPv6Address::QIPv6Address()
extern "C" Q_DECL_EXPORT
QIPv6Address *ritual_ZN12QIPv6AddressC1Ev() {
  return new QIPv6Address();
}

//  QIPv6Address::QIPv6Address(const QIPv6Address &other)
extern "C" Q_DECL_EXPORT
QIPv6Address *ritual_ZN12QIPv6AddressC1ERKS_(const QIPv6Address *other) {
  return new QIPv6Address(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIPv6Address, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIPv6Address() {
  return new QMetaType(QMetaType::fromType<QIPv6Address>());
}
