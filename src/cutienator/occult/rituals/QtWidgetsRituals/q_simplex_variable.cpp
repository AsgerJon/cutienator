//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsimplex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSimplexVariable::QSimplexVariable()
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_ZN16QSimplexVariableC1Ev() {
  return new QSimplexVariable();
}

//  QSimplexVariable::~QSimplexVariable()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSimplexVariableD1Ev(QSimplexVariable *self) {
  delete self;
}

//  QSimplexVariable::QSimplexVariable(const QSimplexVariable &a0)
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_ZN16QSimplexVariableC1ERKS_(
    const QSimplexVariable *a0) {
  return new QSimplexVariable(*a0);
}

//  QSimplexVariable::QSimplexVariable(QSimplexVariable &&a0)
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_ZN16QSimplexVariableC1EOS_(QSimplexVariable *a0) {
  return new QSimplexVariable(std::move(*a0));
}

//  QSimplexVariable &QSimplexVariable::operator=(const QSimplexVariable &a0)
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_ZN16QSimplexVariableaSERKS_(
    QSimplexVariable *self,
    const QSimplexVariable *a0) {
  return &(self->operator=(*a0));
}

//  QSimplexVariable &QSimplexVariable::operator=(QSimplexVariable &&a0)
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_ZN16QSimplexVariableaSEOS_(
    QSimplexVariable *self,
    QSimplexVariable *a0) {
  return &(self->operator=(std::move(*a0)));
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qlist.h>

//  reads the data member qreal QSimplexVariable::result
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QSimplexVariable6result(QSimplexVariable *self) {
  return self->result;
}

//  writes the data member qreal QSimplexVariable::result
extern "C" Q_DECL_EXPORT
void ritual_set_16QSimplexVariable6result(
    QSimplexVariable *self,
    qreal value) {
  self->result = value;
}

//  reads the data member int QSimplexVariable::index
extern "C" Q_DECL_EXPORT
int ritual_get_16QSimplexVariable5index(QSimplexVariable *self) {
  return self->index;
}

//  writes the data member int QSimplexVariable::index
extern "C" Q_DECL_EXPORT
void ritual_set_16QSimplexVariable5index(QSimplexVariable *self, int value) {
  self->index = value;
}

//  QList<QSimplexVariable *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSimplexVariable *> *ritual_list_make_QSimplexVariable_ptr() {
  return new QList<QSimplexVariable *>();
}

//  void QList<QSimplexVariable *>::append(const QSimplexVariable * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSimplexVariable_ptr(
    QList<QSimplexVariable *> *self,
    QSimplexVariable *element) {
  self->append(element);
}

//  qsizetype QList<QSimplexVariable *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSimplexVariable_ptr(
    const QList<QSimplexVariable *> *self) {
  return self->size();
}

//  const QSimplexVariable * &QList<QSimplexVariable *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_list_at_QSimplexVariable_ptr(
    const QList<QSimplexVariable *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSimplexVariable *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSimplexVariable_ptr(QList<QSimplexVariable *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QHash<QSimplexVariable *, qreal>: QHash<QSimplexVariable *, qreal>()
extern "C" Q_DECL_EXPORT
QHash<QSimplexVariable *, qreal> *ritual_map_make_QHash_QSimplexVariable_ptr_qreal() {
  return new QHash<QSimplexVariable *, qreal>();
}

//  QHash<QSimplexVariable *, qreal>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSimplexVariable_ptr_qreal(
    QHash<QSimplexVariable *, qreal> *self,
    QSimplexVariable *key,
    qreal value) {
  self->insert(key, value);
}

//  QHash<QSimplexVariable *, qreal>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSimplexVariable_ptr_qreal(
    const QHash<QSimplexVariable *, qreal> *self) {
  return self->size();
}

//  QHash<QSimplexVariable *, qreal>: the key at a place
extern "C" Q_DECL_EXPORT
QSimplexVariable *ritual_map_key_QHash_QSimplexVariable_ptr_qreal(
    const QHash<QSimplexVariable *, qreal> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QSimplexVariable *, qreal>: the value at a place
extern "C" Q_DECL_EXPORT
qreal ritual_map_value_QHash_QSimplexVariable_ptr_qreal(
    const QHash<QSimplexVariable *, qreal> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSimplexVariable *, qreal>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSimplexVariable_ptr_qreal(
    const QHash<QSimplexVariable *, qreal> *self,
    QSimplexVariable *key) {
  return self->contains(key);
}

//  QHash<QSimplexVariable *, qreal>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
qreal ritual_map_get_QHash_QSimplexVariable_ptr_qreal(
    const QHash<QSimplexVariable *, qreal> *self,
    QSimplexVariable *key) {
  return self->value(key);
}

//  QHash<QSimplexVariable *, qreal>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSimplexVariable_ptr_qreal(
    QHash<QSimplexVariable *, qreal> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QSimplexVariable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSimplexVariable() {
  return new QMetaType(QMetaType::fromType<QSimplexVariable>());
}

//  the QMetaType of QList<QSimplexVariable *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSimplexVariable_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSimplexVariable *>>());
}

//  the QMetaSequence of QList<QSimplexVariable *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSimplexVariable_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSimplexVariable *>>());
}

//  the QMetaType of QHash<QSimplexVariable *, qreal>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSimplexVariable_ptr_qreal() {
  return new QMetaType(QMetaType::fromType<QHash<QSimplexVariable *, qreal>>());
}

//  the QMetaAssociation of QHash<QSimplexVariable *, qreal>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSimplexVariable_ptr_qreal() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSimplexVariable *, qreal>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
