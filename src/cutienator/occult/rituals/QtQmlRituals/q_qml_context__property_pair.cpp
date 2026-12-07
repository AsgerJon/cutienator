//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlcontext.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlcontext.h>

//  QQmlContext::PropertyPair::~PropertyPair()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlContext12PropertyPairD1Ev(
    QQmlContext::PropertyPair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QQmlContext::PropertyPair::PropertyPair()
extern "C" Q_DECL_EXPORT
QQmlContext::PropertyPair *ritual_ZN11QQmlContext12PropertyPairC1Ev() {
  return new QQmlContext::PropertyPair();
}

//  QQmlContext::PropertyPair::PropertyPair(const QQmlContext::PropertyPair
//      &other)
extern "C" Q_DECL_EXPORT
QQmlContext::PropertyPair *ritual_ZN11QQmlContext12PropertyPairC1ERKS0_(
    const QQmlContext::PropertyPair *other) {
  return new QQmlContext::PropertyPair(*other);
}

//  reads the data member QString QQmlContext::PropertyPair::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlContext12PropertyPair4name(
    QQmlContext::PropertyPair *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlContext::PropertyPair::name
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlContext12PropertyPair4name(
    QQmlContext::PropertyPair *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QVariant QQmlContext::PropertyPair::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_11QQmlContext12PropertyPair5value(
    QQmlContext::PropertyPair *self) {
  return &self->value;
}

//  writes the data member QVariant QQmlContext::PropertyPair::value
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlContext12PropertyPair5value(
    QQmlContext::PropertyPair *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<QQmlContext::PropertyPair>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlContext::PropertyPair> *ritual_list_make_QQmlContext__PropertyPair() {
  return new QList<QQmlContext::PropertyPair>();
}

//  void QList<QQmlContext::PropertyPair>::append(const
//      QQmlContext::PropertyPair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlContext__PropertyPair(
    QList<QQmlContext::PropertyPair> *self,
    const QQmlContext::PropertyPair *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlContext::PropertyPair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlContext__PropertyPair(
    const QList<QQmlContext::PropertyPair> *self) {
  return self->size();
}

//  const QQmlContext::PropertyPair
//      &QList<QQmlContext::PropertyPair>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlContext::PropertyPair *ritual_list_at_QQmlContext__PropertyPair(
    const QList<QQmlContext::PropertyPair> *self,
    long long index) {
  return new QQmlContext::PropertyPair(self->at(index));
}

//  QList<QQmlContext::PropertyPair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlContext__PropertyPair(
    QList<QQmlContext::PropertyPair> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlContext::PropertyPair, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlContext_PropertyPair() {
  return new QMetaType(QMetaType::fromType<QQmlContext::PropertyPair>());
}

//  the QMetaType of QList<QQmlContext::PropertyPair>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlContext__PropertyPair() {
  return new QMetaType(QMetaType::fromType<QList<QQmlContext::PropertyPair>>());
}

//  the QMetaSequence of QList<QQmlContext::PropertyPair>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlContext__PropertyPair() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlContext::PropertyPair>>());
}
