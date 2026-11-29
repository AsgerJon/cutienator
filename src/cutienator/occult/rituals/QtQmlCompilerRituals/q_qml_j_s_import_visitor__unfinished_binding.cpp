//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSImportVisitor::UnfinishedBinding::~UnfinishedBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingD1Ev(
    QQmlJSImportVisitor::UnfinishedBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding()
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::UnfinishedBinding *ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingC1Ev() {
  return new QQmlJSImportVisitor::UnfinishedBinding();
}

//  QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding(const
//      QQmlJSImportVisitor::UnfinishedBinding &other)
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::UnfinishedBinding *ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingC1ERKS0_(
    const QQmlJSImportVisitor::UnfinishedBinding *other) {
  return new QQmlJSImportVisitor::UnfinishedBinding(*other);
}

//  reads the data member QQmlJSScope::BindingTargetSpecifier
//      QQmlJSImportVisitor::UnfinishedBinding::specifier
extern "C" Q_DECL_EXPORT
QQmlJSScope::BindingTargetSpecifier ritual_get_19QQmlJSImportVisitor17UnfinishedBinding9specifier(
    QQmlJSImportVisitor::UnfinishedBinding *self) {
  return self->specifier;
}

//  writes the data member QQmlJSScope::BindingTargetSpecifier
//      QQmlJSImportVisitor::UnfinishedBinding::specifier
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor17UnfinishedBinding9specifier(
    QQmlJSImportVisitor::UnfinishedBinding *self,
    QQmlJSScope::BindingTargetSpecifier value) {
  self->specifier = value;
}

//  QList<QQmlJSImportVisitor::UnfinishedBinding>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSImportVisitor::UnfinishedBinding> *ritual_list_make_QQmlJSImportVisitor__UnfinishedBinding() {
  return new QList<QQmlJSImportVisitor::UnfinishedBinding>();
}

//  void QList<QQmlJSImportVisitor::UnfinishedBinding>::append(const
//      QQmlJSImportVisitor::UnfinishedBinding &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSImportVisitor__UnfinishedBinding(
    QList<QQmlJSImportVisitor::UnfinishedBinding> *self,
    const QQmlJSImportVisitor::UnfinishedBinding *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSImportVisitor::UnfinishedBinding>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSImportVisitor__UnfinishedBinding(
    const QList<QQmlJSImportVisitor::UnfinishedBinding> *self) {
  return self->size();
}

//  const QQmlJSImportVisitor::UnfinishedBinding
//      &QList<QQmlJSImportVisitor::UnfinishedBinding>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::UnfinishedBinding *ritual_list_at_QQmlJSImportVisitor__UnfinishedBinding(
    const QList<QQmlJSImportVisitor::UnfinishedBinding> *self,
    long long index) {
  return new QQmlJSImportVisitor::UnfinishedBinding(self->at(index));
}

//  QList<QQmlJSImportVisitor::UnfinishedBinding>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSImportVisitor__UnfinishedBinding(
    QList<QQmlJSImportVisitor::UnfinishedBinding> *self) {
  delete self;
}
