//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::InternalClassTransition::operator==(const
//      InternalClassTransition &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV423InternalClassTransitioneqERKS0_(
    const QV4::InternalClassTransition *self,
    const QV4::InternalClassTransition *other) {
  return self->operator==(*other);
}

//  bool QV4::InternalClassTransition::operator<(const
//      InternalClassTransition &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV423InternalClassTransitionltERKS0_(
    const QV4::InternalClassTransition *self,
    const QV4::InternalClassTransition *other) {
  return self->operator<(*other);
}

//  QV4::InternalClassTransition::~InternalClassTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV423InternalClassTransitionD1Ev(
    QV4::InternalClassTransition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::InternalClassTransition::InternalClassTransition()
extern "C" Q_DECL_EXPORT
QV4::InternalClassTransition *ritual_ZN3QV423InternalClassTransitionC1Ev() {
  return new QV4::InternalClassTransition();
}

//  QV4::InternalClassTransition::InternalClassTransition(const
//      QV4::InternalClassTransition &other)
extern "C" Q_DECL_EXPORT
QV4::InternalClassTransition *ritual_ZN3QV423InternalClassTransitionC1ERKS0_(
    const QV4::InternalClassTransition *other) {
  return new QV4::InternalClassTransition(*other);
}

//  reads the data member Heap::InternalClass *
//      QV4::InternalClassTransition::lookup
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_get_3QV423InternalClassTransition6lookup(
    QV4::InternalClassTransition *self) {
  return self->lookup;
}

//  writes the data member Heap::InternalClass *
//      QV4::InternalClassTransition::lookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV423InternalClassTransition6lookup(
    QV4::InternalClassTransition *self,
    QV4::Heap::InternalClass *value) {
  self->lookup = value;
}

//  reads the data member int QV4::InternalClassTransition::flags
extern "C" Q_DECL_EXPORT
int ritual_get_3QV423InternalClassTransition5flags(
    QV4::InternalClassTransition *self) {
  return self->flags;
}

//  writes the data member int QV4::InternalClassTransition::flags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV423InternalClassTransition5flags(
    QV4::InternalClassTransition *self,
    int value) {
  self->flags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::InternalClassTransition, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_InternalClassTransition() {
  return new QMetaType(QMetaType::fromType<QV4::InternalClassTransition>());
}
