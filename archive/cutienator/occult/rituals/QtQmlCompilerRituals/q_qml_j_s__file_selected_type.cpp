//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscontextualtypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::FileSelectedType::~FileSelectedType()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS16FileSelectedTypeD1Ev(QQmlJS::FileSelectedType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJS::FileSelectedType::FileSelectedType()
extern "C" Q_DECL_EXPORT
QQmlJS::FileSelectedType *ritual_ZN6QQmlJS16FileSelectedTypeC1Ev() {
  return new QQmlJS::FileSelectedType();
}

//  QQmlJS::FileSelectedType::FileSelectedType(const QQmlJS::FileSelectedType
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJS::FileSelectedType *ritual_ZN6QQmlJS16FileSelectedTypeC1ERKS0_(
    const QQmlJS::FileSelectedType *other) {
  return new QQmlJS::FileSelectedType(*other);
}

//  reads the data member QString QQmlJS::FileSelectedType::fileSelector
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS16FileSelectedType12fileSelector(
    QQmlJS::FileSelectedType *self) {
  return new QString(self->fileSelector);
}

//  writes the data member QString QQmlJS::FileSelectedType::fileSelector
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16FileSelectedType12fileSelector(
    QQmlJS::FileSelectedType *self,
    const QString *value) {
  self->fileSelector = *value;
}

//  reads the data member ContextualType QQmlJS::FileSelectedType::type
extern "C" Q_DECL_EXPORT
QQmlJS::ContextualType *ritual_get_6QQmlJS16FileSelectedType4type(
    QQmlJS::FileSelectedType *self) {
  return &self->type;
}

//  writes the data member ContextualType QQmlJS::FileSelectedType::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16FileSelectedType4type(
    QQmlJS::FileSelectedType *self,
    const QQmlJS::ContextualType *value) {
  self->type = *value;
}

//  QList<QQmlJS::FileSelectedType>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJS::FileSelectedType> *ritual_list_make_QQmlJS__FileSelectedType() {
  return new QList<QQmlJS::FileSelectedType>();
}

//  void QList<QQmlJS::FileSelectedType>::append(const
//      QQmlJS::FileSelectedType &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJS__FileSelectedType(
    QList<QQmlJS::FileSelectedType> *self,
    const QQmlJS::FileSelectedType *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJS::FileSelectedType>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJS__FileSelectedType(
    const QList<QQmlJS::FileSelectedType> *self) {
  return self->size();
}

//  const QQmlJS::FileSelectedType
//      &QList<QQmlJS::FileSelectedType>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJS::FileSelectedType *ritual_list_at_QQmlJS__FileSelectedType(
    const QList<QQmlJS::FileSelectedType> *self,
    long long index) {
  return new QQmlJS::FileSelectedType(self->at(index));
}

//  QList<QQmlJS::FileSelectedType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJS__FileSelectedType(
    QList<QQmlJS::FileSelectedType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::FileSelectedType, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_FileSelectedType() {
  return new QMetaType(QMetaType::fromType<QQmlJS::FileSelectedType>());
}

//  the QMetaType of QList<QQmlJS::FileSelectedType>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJS__FileSelectedType() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJS::FileSelectedType>>());
}

//  the QMetaSequence of QList<QQmlJS::FileSelectedType>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJS__FileSelectedType() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJS::FileSelectedType>>());
}
