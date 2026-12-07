//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlabstractbinding_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlabstractbinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlAbstractBinding::RefCount::RefCount()
extern "C" Q_DECL_EXPORT
QQmlAbstractBinding::RefCount *ritual_ZN19QQmlAbstractBinding8RefCountC1Ev() {
  return new QQmlAbstractBinding::RefCount();
}

//  void QQmlAbstractBinding::RefCount::ref()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlAbstractBinding8RefCount3refEv(
    QQmlAbstractBinding::RefCount *self) {
  self->ref();
}

//  int QQmlAbstractBinding::RefCount::deref()
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQmlAbstractBinding8RefCount5derefEv(
    QQmlAbstractBinding::RefCount *self) {
  return self->deref();
}

//  int QQmlAbstractBinding::RefCount::operator int() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QQmlAbstractBinding8RefCountcviEv(
    const QQmlAbstractBinding::RefCount *self) {
  return self->operator int();
}

//  QQmlAbstractBinding::RefCount::~RefCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlAbstractBinding8RefCountD1Ev(
    QQmlAbstractBinding::RefCount *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlAbstractBinding::RefCount::RefCount(const
//      QQmlAbstractBinding::RefCount &other)
extern "C" Q_DECL_EXPORT
QQmlAbstractBinding::RefCount *ritual_ZN19QQmlAbstractBinding8RefCountC1ERKS0_(
    const QQmlAbstractBinding::RefCount *other) {
  return new QQmlAbstractBinding::RefCount(*other);
}

//  reads the data member int QQmlAbstractBinding::RefCount::refCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQmlAbstractBinding8RefCount8refCount(
    QQmlAbstractBinding::RefCount *self) {
  return self->refCount;
}

//  writes the data member int QQmlAbstractBinding::RefCount::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlAbstractBinding8RefCount8refCount(
    QQmlAbstractBinding::RefCount *self,
    int value) {
  self->refCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlAbstractBinding::RefCount, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAbstractBinding_RefCount() {
  return new QMetaType(QMetaType::fromType<QQmlAbstractBinding::RefCount>());
}
