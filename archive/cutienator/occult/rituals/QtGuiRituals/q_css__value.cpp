//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QCss::Value::Value()
extern "C" Q_DECL_EXPORT
QCss::Value *ritual_ZN4QCss5ValueC1Ev() {
  return new QCss::Value();
}

//  QString QCss::Value::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QCss5Value8toStringEv(const QCss::Value *self) {
  return new QString(self->toString());
}

//  QCss::Value::~Value()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss5ValueD1Ev(QCss::Value *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QCss::Value::Value(const QCss::Value &other)
extern "C" Q_DECL_EXPORT
QCss::Value *ritual_ZN4QCss5ValueC1ERKS0_(const QCss::Value *other) {
  return new QCss::Value(*other);
}

//  reads the data member Type QCss::Value::type
extern "C" Q_DECL_EXPORT
QCss::Value::Type ritual_get_4QCss5Value4type(QCss::Value *self) {
  return self->type;
}

//  writes the data member Type QCss::Value::type
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss5Value4type(
    QCss::Value *self,
    QCss::Value::Type value) {
  self->type = value;
}

//  reads the data member QVariant QCss::Value::variant
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_4QCss5Value7variant(QCss::Value *self) {
  return &self->variant;
}

//  writes the data member QVariant QCss::Value::variant
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss5Value7variant(
    QCss::Value *self,
    const QVariant *value) {
  self->variant = *value;
}

//  QList<QCss::Value>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::Value> *ritual_list_make_QCss__Value() {
  return new QList<QCss::Value>();
}

//  void QList<QCss::Value>::append(const QCss::Value &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__Value(
    QList<QCss::Value> *self,
    const QCss::Value *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::Value>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__Value(const QList<QCss::Value> *self) {
  return self->size();
}

//  const QCss::Value &QList<QCss::Value>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::Value *ritual_list_at_QCss__Value(
    const QList<QCss::Value> *self,
    long long index) {
  return new QCss::Value(self->at(index));
}

//  QList<QCss::Value>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__Value(QList<QCss::Value> *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::Value, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Value() {
  return new QMetaType(QMetaType::fromType<QCss::Value>());
}

//  the QMetaType of QList<QCss::Value>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__Value() {
  return new QMetaType(QMetaType::fromType<QList<QCss::Value>>());
}

//  the QMetaSequence of QList<QCss::Value>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__Value() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::Value>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
