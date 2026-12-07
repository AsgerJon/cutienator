//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleHintReturn::QStyleHintReturn(int version, int type)
extern "C" Q_DECL_EXPORT
QStyleHintReturn *ritual_ZN16QStyleHintReturnC1Eii(int version, int type) {
  return new QStyleHintReturn(version, type);
}

//  QStyleHintReturn::~QStyleHintReturn()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QStyleHintReturnD1Ev(QStyleHintReturn *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStyleHintReturn::QStyleHintReturn(const QStyleHintReturn &other)
extern "C" Q_DECL_EXPORT
QStyleHintReturn *ritual_ZN16QStyleHintReturnC1ERKS_(
    const QStyleHintReturn *other) {
  return new QStyleHintReturn(*other);
}

//  reads the data member int QStyleHintReturn::version
extern "C" Q_DECL_EXPORT
int ritual_get_16QStyleHintReturn7version(QStyleHintReturn *self) {
  return self->version;
}

//  writes the data member int QStyleHintReturn::version
extern "C" Q_DECL_EXPORT
void ritual_set_16QStyleHintReturn7version(
    QStyleHintReturn *self,
    int value) {
  self->version = value;
}

//  reads the data member int QStyleHintReturn::type
extern "C" Q_DECL_EXPORT
int ritual_get_16QStyleHintReturn4type(QStyleHintReturn *self) {
  return self->type;
}

//  writes the data member int QStyleHintReturn::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QStyleHintReturn4type(QStyleHintReturn *self, int value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleHintReturn, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintReturn() {
  return new QMetaType(QMetaType::fromType<QStyleHintReturn>());
}
