//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsshadowcheck_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsshadowcheck_p.h>
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSShadowCheck::ResettableStore::ResettableStore()
extern "C" Q_DECL_EXPORT
QQmlJSShadowCheck::ResettableStore *ritual_ZN17QQmlJSShadowCheck15ResettableStoreC1Ev() {
  return new QQmlJSShadowCheck::ResettableStore();
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSShadowCheck::ResettableStore::accumulatorIn
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSShadowCheck15ResettableStore13accumulatorIn(
    QQmlJSShadowCheck::ResettableStore *self) {
  return &self->accumulatorIn;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSShadowCheck::ResettableStore::accumulatorIn
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSShadowCheck15ResettableStore13accumulatorIn(
    QQmlJSShadowCheck::ResettableStore *self,
    const QQmlJSRegisterContent *value) {
  self->accumulatorIn = *value;
}

//  reads the data member int
//      QQmlJSShadowCheck::ResettableStore::instructionOffset
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSShadowCheck15ResettableStore17instructionOffset(
    QQmlJSShadowCheck::ResettableStore *self) {
  return self->instructionOffset;
}

//  writes the data member int
//      QQmlJSShadowCheck::ResettableStore::instructionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSShadowCheck15ResettableStore17instructionOffset(
    QQmlJSShadowCheck::ResettableStore *self,
    int value) {
  self->instructionOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSShadowCheck::ResettableStore>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSShadowCheck::ResettableStore> *ritual_list_make_QQmlJSShadowCheck__ResettableStore() {
  return new QList<QQmlJSShadowCheck::ResettableStore>();
}

//  void QList<QQmlJSShadowCheck::ResettableStore>::append(const
//      QQmlJSShadowCheck::ResettableStore &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSShadowCheck__ResettableStore(
    QList<QQmlJSShadowCheck::ResettableStore> *self,
    const QQmlJSShadowCheck::ResettableStore *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSShadowCheck::ResettableStore>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSShadowCheck__ResettableStore(
    const QList<QQmlJSShadowCheck::ResettableStore> *self) {
  return self->size();
}

//  const QQmlJSShadowCheck::ResettableStore
//      &QList<QQmlJSShadowCheck::ResettableStore>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJSShadowCheck::ResettableStore *ritual_list_at_QQmlJSShadowCheck__ResettableStore(
    const QList<QQmlJSShadowCheck::ResettableStore> *self,
    long long index) {
  return new QQmlJSShadowCheck::ResettableStore(self->at(index));
}

//  QList<QQmlJSShadowCheck::ResettableStore>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSShadowCheck__ResettableStore(
    QList<QQmlJSShadowCheck::ResettableStore> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSShadowCheck::ResettableStore::~ResettableStore()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSShadowCheck15ResettableStoreD1Ev(
    QQmlJSShadowCheck::ResettableStore *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSShadowCheck::ResettableStore, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSShadowCheck_ResettableStore() {
  return new QMetaType(QMetaType::fromType<QQmlJSShadowCheck::ResettableStore>());
}

//  the QMetaType of QList<QQmlJSShadowCheck::ResettableStore>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSShadowCheck__ResettableStore() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSShadowCheck::ResettableStore>>());
}

//  the QMetaSequence of QList<QQmlJSShadowCheck::ResettableStore>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSShadowCheck__ResettableStore() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSShadowCheck::ResettableStore>>());
}
