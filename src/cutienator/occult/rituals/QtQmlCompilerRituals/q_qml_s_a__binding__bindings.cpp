//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_qml_sa_bindings_iterator_value,
//  ritual_cute_qml_sa_bindings_iterator_step and
//  ritual_cute_qml_sa_bindings_iterator_equal, written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtQmlCompiler/qqmlsa.h>
#include <QtCore/qmetatype.h>
#include <QtCore/QMultiHash>
#include <QtCore/QString>

//  QQmlSA::Binding::Bindings::Bindings()
extern "C" Q_DECL_EXPORT
QQmlSA::Binding::Bindings *ritual_ZN6QQmlSA7Binding8BindingsC1Ev() {
  return new QQmlSA::Binding::Bindings();
}

//  QQmlSA::Binding::Bindings::Bindings(const Bindings &a0)
extern "C" Q_DECL_EXPORT
QQmlSA::Binding::Bindings *ritual_ZN6QQmlSA7Binding8BindingsC1ERKS1_(
    const QQmlSA::Binding::Bindings *a0) {
  return new QQmlSA::Binding::Bindings(*a0);
}

//  QQmlSA::Binding::Bindings::~Bindings()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA7Binding8BindingsD1Ev(QQmlSA::Binding::Bindings *self) {
  delete self;
}

//  QMultiHash<QString, Binding>::const_iterator
//      QQmlSA::Binding::Bindings::begin() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Binding>::const_iterator *ritual_ZNK6QQmlSA7Binding8Bindings5beginEv(
    const QQmlSA::Binding::Bindings *self) {
  return new QMultiHash<QString, QQmlSA::Binding>::const_iterator(
      self->begin());
}

//  QMultiHash<QString, Binding>::const_iterator
//      QQmlSA::Binding::Bindings::end() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Binding>::const_iterator *ritual_ZNK6QQmlSA7Binding8Bindings3endEv(
    const QQmlSA::Binding::Bindings *self) {
  return new QMultiHash<QString, QQmlSA::Binding>::const_iterator(
      self->end());
}

//  QMultiHash<QString, Binding>::const_iterator
//      QQmlSA::Binding::Bindings::constBegin() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Binding>::const_iterator *ritual_ZNK6QQmlSA7Binding8Bindings10constBeginEv(
    const QQmlSA::Binding::Bindings *self) {
  return new QMultiHash<QString, QQmlSA::Binding>::const_iterator(
      self->constBegin());
}

//  QMultiHash<QString, Binding>::const_iterator
//      QQmlSA::Binding::Bindings::constEnd() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlSA::Binding>::const_iterator *ritual_ZNK6QQmlSA7Binding8Bindings8constEndEv(
    const QQmlSA::Binding::Bindings *self) {
  return new QMultiHash<QString, QQmlSA::Binding>::const_iterator(
      self->constEnd());
}

//  the QMetaType of QQmlSA::Binding::Bindings, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_Binding_Bindings() {
  return new QMetaType(QMetaType::fromType<QQmlSA::Binding::Bindings>());
}

//  a QMultiHash<QString, QQmlSA::Binding>::const_iterator a ritual of
//      QQmlSA::Binding::Bindings gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSA_Binding_Bindings__QMultiHash_QString_QQmlSA_Binding_const_iterator(
    QMultiHash<QString, QQmlSA::Binding>::const_iterator *self) {
  delete self;
}

//  Written by hand on 2026-12-12, for QQmlSA.Binding.Bindings, whose
//  begin(), constBegin(), end() and constEnd() give a
//  QMultiHash<QString, QQmlSA::Binding>::const_iterator, which has no cute
//  class: Python walks the iterator the ritual of begin() or constBegin()
//  gave up to the one of constEnd(), by public functions of Qt's iterator
//  alone, and removes both after, by the drop ritual above.

//  the binding a QMultiHash<QString, QQmlSA::Binding>::const_iterator Python
//      holds stands at, as its public 'value()' reads it, a copy made for
//      Python to own; never asked of one standing at the end
extern "C" Q_DECL_EXPORT
QQmlSA::Binding *ritual_cute_qml_sa_bindings_iterator_value(
    const QMultiHash<QString, QQmlSA::Binding>::const_iterator *self) {
  return new QQmlSA::Binding(self->value());
}

//  the public 'operator++()' of a
//      QMultiHash<QString, QQmlSA::Binding>::const_iterator Python holds: it
//      steps on to the next binding
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_sa_bindings_iterator_step(
    QMultiHash<QString, QQmlSA::Binding>::const_iterator *self) {
  ++(*self);
}

//  the public 'operator==' of two
//      QMultiHash<QString, QQmlSA::Binding>::const_iterator Python holds:
//      whether they stand at the same place
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_sa_bindings_iterator_equal(
    const QMultiHash<QString, QQmlSA::Binding>::const_iterator *self,
    const QMultiHash<QString, QQmlSA::Binding>::const_iterator *other) {
  return *self == *other;
}
