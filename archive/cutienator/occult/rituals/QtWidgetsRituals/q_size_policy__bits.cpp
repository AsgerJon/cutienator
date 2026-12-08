//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qsizepolicy.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qsizepolicy.h>
#include <QtWidgets/QSizePolicy>

//  Bits QSizePolicy::Bits::transposed() const
extern "C" Q_DECL_EXPORT
QSizePolicy::Bits *ritual_ZNK11QSizePolicy4Bits10transposedEv(
    const QSizePolicy::Bits *self) {
  return new QSizePolicy::Bits(self->transposed());
}

//  QSizePolicy::Bits::Bits()
extern "C" Q_DECL_EXPORT
QSizePolicy::Bits *ritual_ZN11QSizePolicy4BitsC1Ev() {
  return new QSizePolicy::Bits();
}

//  reads the data member quint32 QSizePolicy::Bits::horStretch
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits10horStretch(QSizePolicy::Bits *self) {
  return self->horStretch;
}

//  writes the data member quint32 QSizePolicy::Bits::horStretch
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits10horStretch(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->horStretch = value;
}

//  reads the data member quint32 QSizePolicy::Bits::verStretch
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits10verStretch(QSizePolicy::Bits *self) {
  return self->verStretch;
}

//  writes the data member quint32 QSizePolicy::Bits::verStretch
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits10verStretch(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->verStretch = value;
}

//  reads the data member quint32 QSizePolicy::Bits::horPolicy
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits9horPolicy(QSizePolicy::Bits *self) {
  return self->horPolicy;
}

//  writes the data member quint32 QSizePolicy::Bits::horPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits9horPolicy(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->horPolicy = value;
}

//  reads the data member quint32 QSizePolicy::Bits::verPolicy
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits9verPolicy(QSizePolicy::Bits *self) {
  return self->verPolicy;
}

//  writes the data member quint32 QSizePolicy::Bits::verPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits9verPolicy(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->verPolicy = value;
}

//  reads the data member quint32 QSizePolicy::Bits::ctype
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits5ctype(QSizePolicy::Bits *self) {
  return self->ctype;
}

//  writes the data member quint32 QSizePolicy::Bits::ctype
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits5ctype(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->ctype = value;
}

//  reads the data member quint32 QSizePolicy::Bits::hfw
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits3hfw(QSizePolicy::Bits *self) {
  return self->hfw;
}

//  writes the data member quint32 QSizePolicy::Bits::hfw
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits3hfw(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->hfw = value;
}

//  reads the data member quint32 QSizePolicy::Bits::wfh
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits3wfh(QSizePolicy::Bits *self) {
  return self->wfh;
}

//  writes the data member quint32 QSizePolicy::Bits::wfh
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits3wfh(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->wfh = value;
}

//  reads the data member quint32 QSizePolicy::Bits::retainSizeWhenHidden
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QSizePolicy4Bits20retainSizeWhenHidden(
    QSizePolicy::Bits *self) {
  return self->retainSizeWhenHidden;
}

//  writes the data member quint32 QSizePolicy::Bits::retainSizeWhenHidden
extern "C" Q_DECL_EXPORT
void ritual_set_11QSizePolicy4Bits20retainSizeWhenHidden(
    QSizePolicy::Bits *self,
    quint32 value) {
  self->retainSizeWhenHidden = value;
}

//  a QSizePolicy::Bits a ritual of QSizePolicy::Bits gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSizePolicy_Bits__QSizePolicy_Bits(
    QSizePolicy::Bits *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSizePolicy::Bits::~Bits()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSizePolicy4BitsD1Ev(QSizePolicy::Bits *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSizePolicy::Bits, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSizePolicy_Bits() {
  return new QMetaType(QMetaType::fromType<QSizePolicy::Bits>());
}
