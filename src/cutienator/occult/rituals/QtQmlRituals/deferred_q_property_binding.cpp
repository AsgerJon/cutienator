//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DeferredQPropertyBinding::~DeferredQPropertyBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN24DeferredQPropertyBindingD1Ev(
    DeferredQPropertyBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qproperty.h>
#include <QtCore/qlist.h>

//  DeferredQPropertyBinding::DeferredQPropertyBinding()
extern "C" Q_DECL_EXPORT
DeferredQPropertyBinding *ritual_ZN24DeferredQPropertyBindingC1Ev() {
  return new DeferredQPropertyBinding();
}

//  DeferredQPropertyBinding::DeferredQPropertyBinding(const
//      DeferredQPropertyBinding &other)
extern "C" Q_DECL_EXPORT
DeferredQPropertyBinding *ritual_ZN24DeferredQPropertyBindingC1ERKS_(
    const DeferredQPropertyBinding *other) {
  return new DeferredQPropertyBinding(*other);
}

//  reads the data member QObject * DeferredQPropertyBinding::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_24DeferredQPropertyBinding6target(
    DeferredQPropertyBinding *self) {
  return self->target;
}

//  writes the data member QObject * DeferredQPropertyBinding::target
extern "C" Q_DECL_EXPORT
void ritual_set_24DeferredQPropertyBinding6target(
    DeferredQPropertyBinding *self,
    QObject *value) {
  self->target = value;
}

//  reads the data member int DeferredQPropertyBinding::properyIndex
extern "C" Q_DECL_EXPORT
int ritual_get_24DeferredQPropertyBinding12properyIndex(
    DeferredQPropertyBinding *self) {
  return self->properyIndex;
}

//  writes the data member int DeferredQPropertyBinding::properyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_24DeferredQPropertyBinding12properyIndex(
    DeferredQPropertyBinding *self,
    int value) {
  self->properyIndex = value;
}

//  reads the data member QUntypedPropertyBinding
//      DeferredQPropertyBinding::binding
extern "C" Q_DECL_EXPORT
QUntypedPropertyBinding *ritual_get_24DeferredQPropertyBinding7binding(
    DeferredQPropertyBinding *self) {
  return &self->binding;
}

//  writes the data member QUntypedPropertyBinding
//      DeferredQPropertyBinding::binding
extern "C" Q_DECL_EXPORT
void ritual_set_24DeferredQPropertyBinding7binding(
    DeferredQPropertyBinding *self,
    const QUntypedPropertyBinding *value) {
  self->binding = *value;
}

//  QList<DeferredQPropertyBinding>::QList()
extern "C" Q_DECL_EXPORT
QList<DeferredQPropertyBinding> *ritual_list_make_DeferredQPropertyBinding() {
  return new QList<DeferredQPropertyBinding>();
}

//  void QList<DeferredQPropertyBinding>::append(const
//      DeferredQPropertyBinding &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DeferredQPropertyBinding(
    QList<DeferredQPropertyBinding> *self,
    const DeferredQPropertyBinding *element) {
  self->append(*element);
}

//  qsizetype QList<DeferredQPropertyBinding>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DeferredQPropertyBinding(
    const QList<DeferredQPropertyBinding> *self) {
  return self->size();
}

//  const DeferredQPropertyBinding
//      &QList<DeferredQPropertyBinding>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DeferredQPropertyBinding *ritual_list_at_DeferredQPropertyBinding(
    const QList<DeferredQPropertyBinding> *self,
    long long index) {
  return new DeferredQPropertyBinding(self->at(index));
}

//  QList<DeferredQPropertyBinding>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DeferredQPropertyBinding(
    QList<DeferredQPropertyBinding> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DeferredQPropertyBinding, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DeferredQPropertyBinding() {
  return new QMetaType(QMetaType::fromType<DeferredQPropertyBinding>());
}

//  the QMetaType of QList<DeferredQPropertyBinding>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DeferredQPropertyBinding() {
  return new QMetaType(QMetaType::fromType<QList<DeferredQPropertyBinding>>());
}

//  the QMetaSequence of QList<DeferredQPropertyBinding>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DeferredQPropertyBinding() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DeferredQPropertyBinding>>());
}
