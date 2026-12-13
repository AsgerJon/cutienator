//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_qml_sa_methods_iterator_value,
//  ritual_cute_qml_sa_methods_iterator_step and
//  ritual_cute_qml_sa_methods_iterator_equal, written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtQmlCompiler/qqmlsa.h>
#include <QtCore/qmetatype.h>
#include <QtCore/QMultiHash>
#include <QtCore/QString>

//  QQmlSA::Method::Methods::Methods()
extern "C" Q_DECL_EXPORT
QQmlSA::Method::Methods *ritual_ZN6QQmlSA6Method7MethodsC1Ev() {
  return new QQmlSA::Method::Methods();
}

//  QQmlSA::Method::Methods::Methods(const Methods &a0)
extern "C" Q_DECL_EXPORT
QQmlSA::Method::Methods *ritual_ZN6QQmlSA6Method7MethodsC1ERKS1_(
    const QQmlSA::Method::Methods *a0) {
  return new QQmlSA::Method::Methods(*a0);
}

//  QQmlSA::Method::Methods::~Methods()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA6Method7MethodsD1Ev(QQmlSA::Method::Methods *self) {
  delete self;
}

//  QMultiHash<QString, Method>::const_iterator
//      QQmlSA::Method::Methods::begin() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Method>::const_iterator *ritual_ZNK6QQmlSA6Method7Methods5beginEv(
    const QQmlSA::Method::Methods *self) {
  return new QMultiHash<QString, QQmlSA::Method>::const_iterator(
      self->begin());
}

//  QMultiHash<QString, Method>::const_iterator
//      QQmlSA::Method::Methods::end() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Method>::const_iterator *ritual_ZNK6QQmlSA6Method7Methods3endEv(
    const QQmlSA::Method::Methods *self) {
  return new QMultiHash<QString, QQmlSA::Method>::const_iterator(
      self->end());
}

//  QMultiHash<QString, Method>::const_iterator
//      QQmlSA::Method::Methods::constBegin() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Method>::const_iterator *ritual_ZNK6QQmlSA6Method7Methods10constBeginEv(
    const QQmlSA::Method::Methods *self) {
  return new QMultiHash<QString, QQmlSA::Method>::const_iterator(
      self->constBegin());
}

//  QMultiHash<QString, Method>::const_iterator
//      QQmlSA::Method::Methods::constEnd() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Method>::const_iterator *ritual_ZNK6QQmlSA6Method7Methods8constEndEv(
    const QQmlSA::Method::Methods *self) {
  return new QMultiHash<QString, QQmlSA::Method>::const_iterator(
      self->constEnd());
}

//  the QMetaType of QQmlSA::Method::Methods, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_Method_Methods() {
  return new QMetaType(QMetaType::fromType<QQmlSA::Method::Methods>());
}

//  a QMultiHash<QString, QQmlSA::Method>::const_iterator a ritual of
//      QQmlSA::Method::Methods gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSA_Method_Methods__QMultiHash_QString_QQmlSA_Method_const_iterator(
    QMultiHash<QString, QQmlSA::Method>::const_iterator *self) {
  delete self;
}

//  Written by hand on 2026-12-12, for QQmlSA.Method.Methods, whose begin(),
//  constBegin(), end() and constEnd() give a
//  QMultiHash<QString, QQmlSA::Method>::const_iterator, which has no cute
//  class: Python walks the iterator the ritual of begin() or constBegin()
//  gave up to the one of constEnd(), by public functions of Qt's iterator
//  alone, and removes both after, by the drop ritual above.

//  the method a QMultiHash<QString, QQmlSA::Method>::const_iterator Python
//      holds stands at, as its public 'value()' reads it, a copy made for
//      Python to own; never asked of one standing at the end
extern "C" Q_DECL_EXPORT
QQmlSA::Method *ritual_cute_qml_sa_methods_iterator_value(
    const QMultiHash<QString, QQmlSA::Method>::const_iterator *self) {
  return new QQmlSA::Method(self->value());
}

//  the public 'operator++()' of a
//      QMultiHash<QString, QQmlSA::Method>::const_iterator Python holds: it
//      steps on to the next method
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_sa_methods_iterator_step(
    QMultiHash<QString, QQmlSA::Method>::const_iterator *self) {
  ++(*self);
}

//  the public 'operator==' of two
//      QMultiHash<QString, QQmlSA::Method>::const_iterator Python holds:
//      whether they stand at the same place
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_sa_methods_iterator_equal(
    const QMultiHash<QString, QQmlSA::Method>::const_iterator *self,
    const QMultiHash<QString, QQmlSA::Method>::const_iterator *other) {
  return *self == *other;
}
